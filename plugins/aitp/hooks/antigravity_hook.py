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


def latest_turn_markers(transcript_path):
    """Return (user_key, wakeup_key) from an Antigravity transcript.

    wakeup_key is only populated when a SYSTEM_MESSAGE arrives after the latest
    USER_INPUT step (such as a completed background Codex command waking the
    session after the previous turn already finished).
    """
    if not isinstance(transcript_path, str) or not transcript_path:
        return None, None
    last_user = None
    last_wakeup = None
    try:
        with open(transcript_path, encoding="utf-8", errors="replace") as fh:
            for record in tidy.transcript_records(fh):
                kind = record.get("type")
                step_idx = record.get("step_index")
                ts = record.get("created_at")
                if kind == "USER_INPUT" and record.get("source") in (None, "USER_EXPLICIT"):
                    if step_idx is not None:
                        last_user = f"step:{step_idx}"
                    elif ts:
                        last_user = f"ts:{ts}"
                    last_wakeup = None
                elif kind == "SYSTEM_MESSAGE" and record.get("source") == "SYSTEM":
                    if step_idx is not None:
                        last_wakeup = f"wakeup:step:{step_idx}"
                    elif ts:
                        last_wakeup = f"wakeup:ts:{ts}"
    except OSError:
        return None, None
    return last_user, last_wakeup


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
    raw_user_key, wakeup_key = latest_turn_markers(event.get("transcriptPath"))
    user_key = resolve_user_key(event, raw_user_key)

    # Detect a post-turn background wakeup (e.g., a completed background Codex job)
    # without resetting start on mid-turn system messages.
    is_wakeup = (
        bool(previous.get("turn_ended"))
        and bool(wakeup_key)
        and previous.get("user_key", previous.get("turn_key")) == user_key
        and previous.get("turn_key") != wakeup_key
    )
    turn_key = wakeup_key if is_wakeup else user_key

    # PreInvocation fires before every model call in a tool-call loop.
    # Only run turn-start bookkeeping and cues once per user turn or wakeup turn.
    if previous.get("turn_key") == turn_key:
        emit({})
        return 0

    start_ts = (previous.get("stop_time") or time.time()) if is_wakeup else time.time()
    tidy.save_state(codex_event, {
        "start": start_ts,
        "cwd": cwd,
        "turn_key": turn_key,
        "user_key": user_key,
        "turn_ended": False,
    })

    if os.environ.get("AITP_TIDY", "").lower() not in ("off", "0", "false"):
        context = [tidy.DECISION_CUE] if previous.get("decision_asked") else []
        offer = tidy.consolidation_offer(codex_event)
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

    codex_event = {
        "session_id": event.get("conversationId") or "default",
        "cwd": resolve_cwd(event),
        "transcript_path": event.get("transcriptPath"),
        "stop_hook_active": bool(event.get("continuationActive")),
    }

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        tidy.reply_end(codex_event)

    raw = buf.getvalue().strip()
    if not raw:
        emit({})
        return 0

    try:
        out = json.loads(raw)
    except ValueError:
        emit({})
        return 0

    if isinstance(out, dict) and out.get("decision") == "block" and out.get("reason"):
        emit({"decision": "continue", "reason": out["reason"]})
        return 0

    state = tidy.load_state(codex_event)
    if state:
        state["turn_ended"] = True
        state["stop_time"] = time.time()
        tidy.save_state(codex_event, state)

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
