#!/usr/bin/env python3
"""Antigravity lifecycle hook adapter for the AITP plugin.

Bridges Antigravity's hooks.json camelCase JSON stdin/stdout contract to AITP's
session-start reminder and tidy.py reply/architecture checks:

  python3 hooks/antigravity_hook.py --session-start    -> SessionStart
  python3 hooks/antigravity_hook.py --pre-invocation   -> PreInvocation (once per user turn)
  python3 hooks/antigravity_hook.py --stop             -> Stop
"""
import contextlib
import hashlib
import io
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import tidy  # noqa: E402


def read_event():
    try:
        data = json.load(sys.stdin)
        return data if isinstance(data, dict) else {}
    except ValueError:
        return {}


def emit(payload):
    print(json.dumps(payload))


def resolve_cwd(event):
    cwd = event.get("cwd")
    if isinstance(cwd, str) and cwd:
        return cwd
    workspaces = event.get("workspacePaths")
    if isinstance(workspaces, list):
        for w in workspaces:
            if isinstance(w, str) and w:
                return w
    return os.getcwd()


def latest_transcript_info(transcript_path):
    """Return (last_user, last_wakeup, max_step) from an Antigravity transcript.

    last_wakeup is only populated when a non-Stop-hook SYSTEM_MESSAGE arrives
    after the latest USER_INPUT step (such as a completed background task
    waking the session after the previous turn already finished).
    """
    if not isinstance(transcript_path, str) or not transcript_path:
        return None, None, None
    last_user = None
    last_wakeup = None
    max_step = None
    try:
        with open(transcript_path, encoding="utf-8", errors="replace") as fh:
            for record in tidy.transcript_records(fh):
                kind = record.get("type")
                step_idx = record.get("step_index")
                ts = record.get("created_at")
                if isinstance(step_idx, int) and not isinstance(step_idx, bool):
                    max_step = step_idx if max_step is None else max(max_step, step_idx)
                if kind == "USER_INPUT" and record.get("source") in (None, "USER_EXPLICIT"):
                    if step_idx is not None:
                        last_user = f"step:{step_idx}"
                    elif ts:
                        last_user = f"ts:{ts}"
                    last_wakeup = None
                elif kind == "SYSTEM_MESSAGE" and record.get("source") == "SYSTEM":
                    content = str(record.get("content") or "")
                    if "Stop hook blocked termination:" in content:
                        continue
                    if step_idx is not None:
                        last_wakeup = f"wakeup:step:{step_idx}"
                    elif ts:
                        last_wakeup = f"wakeup:ts:{ts}"
    except OSError:
        return None, None, None
    return last_user, last_wakeup, max_step


def latest_turn_markers(transcript_path):
    """Return (user_key, wakeup_key) from an Antigravity transcript."""
    return latest_transcript_info(transcript_path)[:2]


def resolve_user_key(event, user_key):
    if user_key:
        return user_key
    initial_steps = event.get("initialNumSteps")
    last_input = str(event.get("lastUserInput") or "")
    digest = hashlib.sha1(last_input.encode("utf-8")).hexdigest()[:12]
    if initial_steps is not None:
        return f"init:{initial_steps}:{digest}"
    return f"input:{digest}"


def handle_session_start():
    path = os.path.join(HERE, "session-start.txt")
    try:
        text = open(path, encoding="utf-8").read().strip()
    except OSError:
        text = ""
    if not text:
        emit({})
        return 0
    emit({"injectSteps": [{"systemMessage": {"systemMessage": text}}]})
    return 0


def handle_pre_invocation(event):
    session_id = event.get("conversationId") or "default"
    cwd = resolve_cwd(event)
    codex_event = {"session_id": session_id, "cwd": cwd}
    previous = tidy.load_state(codex_event)
    raw_user_key, wakeup_key, _ = latest_transcript_info(event.get("transcriptPath"))
    user_key = resolve_user_key(event, raw_user_key)

    # Detect a post-turn background wakeup (e.g., a completed background Codex job)
    # without resetting start on mid-turn system messages or pre-stop messages.
    is_wakeup = (
        bool(previous.get("turn_ended"))
        and bool(wakeup_key)
        and previous.get("user_key", previous.get("turn_key")) == user_key
        and previous.get("turn_key") != wakeup_key
        and previous.get("last_wakeup_at_stop") != wakeup_key
    )
    turn_key = wakeup_key if is_wakeup else user_key

    # PreInvocation fires before every model call in a tool-call loop.
    # Only run turn-start bookkeeping and cues once per user turn or wakeup turn.
    if previous.get("turn_key") == turn_key:
        emit({})
        return 0

    start_ts = (previous.get("stop_time") or time.time()) if is_wakeup else time.time()
    since_step = previous.get("stop_step") if is_wakeup else None
    new_state = {
        "start": start_ts,
        "cwd": cwd,
        "turn_key": turn_key,
        "user_key": user_key,
        "since_step": since_step,
        "turn_ended": False,
        "stop_blocked": False,
    }
    if is_wakeup and previous.get("decision_asked"):
        new_state["decision_asked"] = True
    tidy.save_state(codex_event, new_state)

    if os.environ.get("AITP_TIDY", "").lower() not in ("off", "0", "false"):
        context = [tidy.DECISION_CUE] if (not is_wakeup and previous.get("decision_asked")) else []
        offer = tidy.consolidation_offer(codex_event) if not is_wakeup else None
        if offer:
            context.append(offer)
        if context:
            emit({"injectSteps": [{"systemMessage": {"systemMessage": "\n\n".join(context)}}]})
        else:
            emit({})
    else:
        emit({})

    now = time.time()
    try:
        for name in os.listdir(tidy.STATE_DIR):
            p = os.path.join(tidy.STATE_DIR, name)
            try:
                if now - os.stat(p).st_mtime > 7 * 86400:
                    os.remove(p)
            except OSError:
                pass
    except OSError:
        pass
    return 0


def handle_stop(event):
    if os.environ.get("AITP_TIDY", "").lower() in ("off", "0", "false"):
        emit({})
        return 0

    # Only run the end-of-reply architecture check on normal turn completion.
    reason_code = event.get("terminationReason")
    if reason_code and reason_code != "NO_TOOL_CALL":
        emit({})
        return 0

    # Stay silent while background tasks/subagents are still running;
    # keep turn_ended=False so start covers edits made before and during background work.
    if event.get("fullyIdle") is False:
        emit({})
        return 0

    session_id = event.get("conversationId") or "default"
    cwd = resolve_cwd(event)
    transcript_path = event.get("transcriptPath")
    raw_user_key, wakeup_key, max_step = latest_transcript_info(transcript_path)
    user_key = resolve_user_key(event, raw_user_key)

    base_event = {"session_id": session_id, "cwd": cwd}
    state = tidy.load_state(base_event)
    current_turn_key = state.get("turn_key")
    if not current_turn_key or state.get("user_key", current_turn_key) != user_key:
        current_turn_key = user_key

    already_blocked = (
        bool(state.get("stop_blocked"))
        and state.get("stop_blocked_turn") == current_turn_key
    )
    stop_hook_active = bool(event.get("continuationActive")) or already_blocked

    codex_event = {
        "session_id": session_id,
        "cwd": cwd,
        "transcript_path": transcript_path,
        "stop_hook_active": stop_hook_active,
        "since_step": state.get("since_step"),
    }

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        tidy.reply_end(codex_event)

    out = None
    raw = buf.getvalue().strip()
    if raw:
        try:
            out = json.loads(raw)
        except ValueError:
            out = None

    state = tidy.load_state(base_event) or {
        "cwd": cwd,
        "turn_key": current_turn_key,
        "user_key": user_key,
    }
    if isinstance(out, dict) and out.get("decision") == "block" and out.get("reason"):
        state["turn_key"] = state.get("turn_key") or current_turn_key
        state["user_key"] = state.get("user_key") or user_key
        state["turn_ended"] = False
        state["stop_blocked"] = True
        state["stop_blocked_turn"] = state["turn_key"]
        tidy.save_state(base_event, state)
        emit({"decision": "continue", "reason": out["reason"]})
        return 0

    state["turn_key"] = state.get("turn_key") or current_turn_key
    state["user_key"] = state.get("user_key") or user_key
    state["turn_ended"] = True
    state["stop_time"] = time.time()
    state["stop_blocked"] = False
    state.pop("stop_blocked_turn", None)
    if max_step is not None:
        state["stop_step"] = max_step
    if wakeup_key is not None:
        state["last_wakeup_at_stop"] = wakeup_key
    else:
        state.pop("last_wakeup_at_stop", None)
    tidy.save_state(base_event, state)

    emit({})
    return 0


def main(argv):
    mode = argv[0] if argv else ""
    event = read_event()
    if mode == "--session-start":
        return handle_session_start()
    if mode == "--pre-invocation":
        return handle_pre_invocation(event)
    if mode == "--stop":
        return handle_stop(event)
    emit({})
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
