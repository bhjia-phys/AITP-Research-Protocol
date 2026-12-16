#!/usr/bin/env python3
"""Antigravity lifecycle hook adapter for the AITP plugin.

Bridges Antigravity's hooks.json camelCase JSON stdin/stdout contract to AITP's
session-start reminder and tidy.py reply/architecture checks:

  python3 hooks/antigravity_hook.py --session-start    -> SessionStart
  python3 hooks/antigravity_hook.py --pre-invocation   -> PreInvocation (once per user turn)
  python3 hooks/antigravity_hook.py --stop             -> Stop
"""
import hashlib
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


def latest_transcript_info(transcript_path, records=None):
    """Read the latest user turn, optionally retaining its planner steps for Stop."""
    last_user = last_wakeup = max_step = None
    if not transcript_path:
        return None, None, None
    try:
        with open(transcript_path, "rb") as fh:
            for row in tidy.turn_records(fh, antigravity=True):
                kind = row.get("type")
                step = row.get("step_index")
                if type(step) is int:
                    max_step = step if max_step is None else max(max_step, step)
                    key = f"step:{step}"
                elif row.get("created_at"):
                    key = "ts:" + row["created_at"]
                else:
                    key = None
                if kind == "USER_INPUT" and row.get("source") in (None, "USER_EXPLICIT"):
                    last_user, last_wakeup = key, None
                elif kind == "SYSTEM_MESSAGE" and row.get("source") == "SYSTEM" and key:
                    if "Stop hook blocked termination:" not in str(row.get("content")):
                        last_wakeup = "wakeup:" + key
                if records is not None and kind in ("USER_INPUT", "PLANNER_RESPONSE"):
                    records.append(row)
    except OSError:
        return None, None, None
    return last_user, last_wakeup, max_step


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
    if tidy.disabled():
        emit({})
        return 0
    session_id = event.get("conversationId") or "default"
    cwd = resolve_cwd(event)
    codex_event = {"session_id": session_id, "cwd": cwd}
    previous = tidy.load_state(codex_event)
    raw_user_key, wakeup_key, _ = latest_transcript_info(event.get("transcriptPath"))
    if not raw_user_key and event.get("invocationNum", 0) and previous and not previous.get("turn_ended"):
        emit({})
        return 0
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
    # Further tool steps in the same wakeup must keep the original time and step boundary.
    if previous.get("user_key") == user_key and not is_wakeup:
        emit({})
        return 0
    turn_key = wakeup_key if is_wakeup else user_key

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

    context = []
    if is_wakeup:
        # A background worker may have written through a shell. Time alone never
        # attributes a file or justifies another model call.
        topic = tidy.find_topic(cwd)
        if topic:
            files, complete = tidy.changed_in(topic, start_ts)
            if files:
                context.append("AITP: possible changes while idle (paths only, ownership unknown). "
                               "Check only outputs belonging to your background task within scope. "
                               + json.dumps(files[:tidy.LIST_MAX])
                               + (" (partial list)" if not complete or len(files) > tidy.LIST_MAX else ""))
    else:
        if previous.get("decision_asked"):
            context.append(tidy.DECISION_CUE)
        offer = tidy.consolidation_offer(codex_event)
        if offer:
            context.append(offer)
    emit({"injectSteps": [{"systemMessage": {"systemMessage": "\n\n".join(context)}}]} if context else {})
    tidy.prune_turns()
    return 0


def handle_stop(event):
    if tidy.disabled():
        emit({})
        return 0

    # Only check note links on normal turn completion.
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
    rows = []
    raw_user_key, wakeup_key, max_step = latest_transcript_info(transcript_path, rows)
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

    # A planner call alone may be a failed attempt. Require a contemporaneous write too.
    user_time, edited, asked = tidy.antigravity_transcript_edits(rows, cwd, since_step=state.get("since_step"))
    start = state.get("start", user_time)
    confirmed = []
    for path in edited:
        try:
            if start is not None and os.path.getmtime(path) >= start:
                confirmed.append(path)
        except OSError:
            pass
    reason = tidy.reply_reason(dict(base_event, stop_hook_active=stop_hook_active),
                               (user_time, confirmed, asked))
    state = tidy.load_state(base_event) or {
        "cwd": cwd,
        "turn_key": current_turn_key,
        "user_key": user_key,
    }
    if reason:
        state["turn_key"] = state.get("turn_key") or current_turn_key
        state["user_key"] = state.get("user_key") or user_key
        state["turn_ended"] = False
        state["stop_blocked"] = True
        state["stop_blocked_turn"] = state["turn_key"]
        tidy.save_state(base_event, state)
        emit({"decision": "continue", "reason": reason})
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
