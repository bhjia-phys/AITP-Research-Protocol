#!/usr/bin/env python3
"""AITP end-of-reply check: did this reply's changes keep the topic's architecture?

Two hook entry points (stdin is the host's hook event JSON):
  python3 tidy.py --turn-start   UserPromptSubmit: remember when this reply began; if the previous
                                 reply asked the researcher for a decision, remind this reply
                                 to record the answer (the only output of this entry point)
  python3 tidy.py --reply-end    Stop: list the files this reply changed and, if any, ask once
                                 for the check in skills/aitp-memory/references/tidy.md

The same entry points watch a main note's size budget (BUDGET below, from aitp-writing's
research-note.md): the Stop check names a changed research.md that is over budget, and the first
prompt of a day in an over-budget topic carries one line asking to offer the consolidation pass.

"Asked for a decision" means the reply contains a request line "Decision needed:", the form
that aitp-human-brainstorming gives every request; it is read from the Stop event's
last_assistant_message or the main session transcript.
Manual use:
  python3 tidy.py --status [DIR] [--hours H]   files changed in DIR's topic in the last H hours

"Changed in this reply" is the union of two sets:
- every file in the session's owning topic whose modification time is after the reply began. This covers the main agent's
  edits, its shell commands and the work of its subagents;
- paths recorded by the main session's Claude file-edit tools or completed Codex patches
  during the turn, when a topic can be found for them.

It skips hidden folders, environments, nested repositories, caches, build output and frozen
before/ and provenance/snapshots/ copies. It stays silent when:
- nothing changed;
- the session is outside a topic and edited none;
- the stop is the hook's own continuation (stop_hook_active);
- AITP_TIDY is "off" or "0".

The check itself is done by the agent, following the rules. Nothing is moved or applied by this
script, and it writes nothing inside a topic; its only state is the turn start and whether a
decision was asked, kept in ~/.cache/aitp/turns/. Standard library only.
"""
import hashlib, json, os, re, sys, time
from datetime import datetime
from itertools import chain

# A request line, not a quoted template ("Decision needed: <one question>").
DECISION = re.compile(r"(?m)^[\s>*_`#-]*(?:Decision needed|需要(?:你|您)?决定)\s*(?:\*\*)?\s*[:：](?!\s*(?:\*\*)?\s*<)")
DECISION_CUE = (
    "AITP: your previous reply asked the researcher for a decision ('Decision needed:'). If this "
    "message answers it, record the decision where the work it constrains will see it: the owning "
    "research.md's decisions format, with the date, the scope and the researcher's own words, and "
    "update the Current work entry that was waiting. If it does not answer it, that entry stays "
    "'waiting on the researcher'. Never record a decision the researcher did not make."
)

SKIP_DIRS = {
    "__pycache__", "node_modules", "build", "dist", "before", ".venv", "venv",
    "target", "cmake-build-debug", "cmake-build-release", "CMakeFiles", "htmlcov",
}
EDIT_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}


def extra_skip_dirs():
    raw = os.environ.get("AITP_TIDY_SKIP_DIRS", "")
    return {item.strip() for item in raw.split(",") if item.strip()}
LIST_MAX = 20
SCAN_BUDGET_S = 3.0
STATE_DIR = os.path.join(os.path.expanduser("~"), ".cache", "aitp", "turns")
TOPIC_STATE_DIR = os.path.join(os.path.expanduser("~"), ".cache", "aitp", "topics")
# The main-note size budget of aitp-writing's research-note.md; past it, a consolidation pass is offered.
BUDGET = {"lines": 400, "opening": 30, "entries": 7}
OFFER_INTERVAL_S = 86400
HERE = os.path.dirname(os.path.abspath(__file__))
RULES = os.path.normpath(os.path.join(HERE, "..", "skills", "aitp-memory", "references", "tidy.md"))
sys.path.insert(0, os.path.join(HERE, "..", "skills", "aitp-memory", "scripts"))
from topic_layout import current_entries, material_dirs

with open(os.path.join(HERE, "..", "assets", "placement-rules.json"), encoding="utf-8") as f:
    MATERIAL_DIRS = material_dirs(json.load(f))


def find_topic(start):
    d = os.path.abspath(start)
    if os.path.isfile(d):
        d = os.path.dirname(d)
    candidates = []
    while True:
        if os.path.isfile(os.path.join(d, "research.md")):
            candidates.append(d)
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    owner = None
    for candidate in reversed(candidates):
        if owner is None or MATERIAL_DIRS.isdisjoint(os.path.relpath(candidate, owner).split(os.sep)):
            owner = candidate
    return owner


def state_file(session):
    return os.path.join(STATE_DIR, hashlib.sha1(str(session).encode("utf-8")).hexdigest()[:16] + ".json")


def skipped(rel):
    parts = rel.split("/")
    skip = SKIP_DIRS | extra_skip_dirs()
    if any(p.startswith(".") or p in skip for p in parts[:-1]) or parts[-1].startswith("."):
        return True
    if "provenance" in parts and "snapshots" in parts:
        return True
    return parts[-1].endswith((".pyc", ".swp", "~"))


def changed_in(topic, since):
    """Files under topic modified after since: (list of rel, complete)."""
    out, t0 = [], time.time()
    skip = SKIP_DIRS | extra_skip_dirs()
    for dp, dns, fns in os.walk(topic):
        if dp != topic and any(os.path.exists(os.path.join(dp, x)) for x in (".git", "pyvenv.cfg", "conda-meta")):
            dns[:] = []
            continue
        rel_dir = os.path.relpath(dp, topic).replace(os.sep, "/")
        dns[:] = [d for d in dns if not d.startswith(".") and d not in skip
                  and not (d == "snapshots" and rel_dir.split("/")[-1] == "provenance")]
        for fn in fns:
            rel = (fn if rel_dir == "." else rel_dir + "/" + fn)
            if skipped(rel):
                continue
            try:
                if os.stat(os.path.join(dp, fn)).st_mtime > since:
                    out.append(rel)
            except OSError:
                pass
        if time.time() - t0 > SCAN_BUDGET_S:
            return sorted(out), False
    return sorted(out), True


def parse_time(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def transcript_records(lines):
    for line in lines:
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if isinstance(record, dict):
            yield record


def codex_change_paths(changes, cwd):
    if not isinstance(changes, dict):
        return
    for path, change in changes.items():
        yield os.path.join(cwd, path)
        destination = change.get("move_path") if isinstance(change, dict) else None
        if isinstance(destination, str) and destination:
            yield os.path.join(cwd, destination)


def codex_patch_receipt(output, cwd):
    # Some native apply_patch results contain a serialized command result.
    if isinstance(output, str) and output.startswith("{"):
        try:
            output = json.loads(output)
        except ValueError:
            return
    if isinstance(output, dict):
        if (output.get("metadata") or {}).get("exit_code", 0) != 0:
            return
        output = output.get("output")
    blocks = output if isinstance(output, list) else [{"text": output}]
    for block in blocks:
        receipt = block.get("text") if isinstance(block, dict) else None
        if isinstance(receipt, str):
            lines = receipt.splitlines()
            if lines and lines[0] == "Success. Updated the following files:":
                for line in lines[1:]:
                    if line.startswith(("A ", "M ", "D ")) and line[2:]:
                        yield os.path.join(cwd, line[2:])


def codex_transcript_edits(records, cwd, since, turn_id):
    last_user, edits, asked = None, set(), False
    session_id = active_turn = None
    structured_turn = False
    patch_calls = set()
    for record in records:
        kind = record.get("type")
        data = record.get("payload")
        if not isinstance(data, dict):
            continue
        if kind in ("session_meta", "turn_context"):
            cwd = data.get("cwd") or cwd
            if kind == "session_meta":
                session_id = data.get("id")
            continue
        if session_id and data.get("thread_id") and data["thread_id"] != session_id:
            continue
        event = data.get("type")
        item = data.get("item") or {}
        timestamp = parse_time(record.get("timestamp"))
        if kind == "event_msg" and event == "task_started":
            active_turn = data.get("turn_id")
            structured_turn = True
        if turn_id and (data.get("turn_id") or active_turn) not in (None, turn_id):
            continue
        # A user can steer an active turn after it has already changed files.
        # In older transcripts without task_started, a user message starts the turn.
        if kind == "event_msg":
            user_event = event == "user_message" or (event == "item_completed" and item.get("type") == "UserMessage")
            begins_turn = event == "task_started" or (active_turn is None and user_event)
            structured_turn |= user_event
        else:
            begins_turn = (not structured_turn and kind == "response_item" and event == "message"
                           and data.get("role") == "user")
        if begins_turn:
            last_user, asked = timestamp, False
            edits.clear()
            patch_calls.clear()
            continue
        if since is not None and timestamp is not None and timestamp < since:
            continue
        if kind == "event_msg":
            if event == "item_completed" and item.get("type") == "FileChange" and item.get("status") == "completed":
                edits.update(codex_change_paths(item.get("changes"), cwd))
            elif event == "patch_apply_end" and data.get("success") is True:
                edits.update(codex_change_paths(data.get("changes"), cwd))
        elif kind == "response_item":
            call_id = data.get("call_id")
            if event in ("function_call", "custom_tool_call") and data.get("name") == "apply_patch" and call_id:
                patch_calls.add(call_id)
            elif event in ("function_call_output", "custom_tool_call_output") and call_id in patch_calls:
                patch_calls.remove(call_id)
                edits.update(codex_patch_receipt(data.get("output"), cwd))
            elif event == "message" and data.get("role") == "assistant" and data.get("phase") in (None, "final_answer"):
                asked |= any(block.get("type") == "output_text" and DECISION.search(block.get("text", ""))
                             for block in data.get("content", []) if isinstance(block, dict))
    return last_user, edits, asked


def claude_transcript_edits(records, cwd):
    last_user, edits, asked = None, [], False
    for e in records:
        msg = e.get("message") or {}
        content = msg.get("content")
        if e.get("type") == "user" and not e.get("isSidechain"):
            is_tool_result = isinstance(content, list) and any(
                isinstance(c, dict) and c.get("type") == "tool_result" for c in content)
            if not is_tool_result:
                last_user, edits, asked = parse_time(e.get("timestamp")), [], False
        elif e.get("type") == "assistant" and isinstance(content, list) and not e.get("isSidechain"):
            for c in content:
                if not isinstance(c, dict):
                    continue
                if c.get("type") == "tool_use" and c.get("name") in EDIT_TOOLS:
                    p = (c.get("input") or {}).get("file_path") or (c.get("input") or {}).get("notebook_path")
                    if p:
                        edits.append(os.path.join(cwd, p))
                elif c.get("type") == "text" and DECISION.search(c.get("text") or ""):
                    asked = True
    return last_user, [p for p in edits if os.path.exists(p)], asked


def antigravity_unwrap_arg(val):
    if isinstance(val, str) and len(val) >= 2 and val[0] == '"' and val[-1] == '"':
        try:
            unwrapped = json.loads(val)
            if isinstance(unwrapped, str):
                return unwrapped
        except ValueError:
            pass
    return val


def antigravity_transcript_edits(records, cwd, since_step=None):
    last_user, edits, asked = None, [], False
    for record in records:
        kind = record.get("type")
        step_idx = record.get("step_index")
        if kind == "USER_INPUT" and record.get("source") in (None, "USER_EXPLICIT"):
            last_user, edits, asked = parse_time(record.get("created_at")), [], False
            continue
        if (since_step is not None and isinstance(step_idx, int)
                and not isinstance(step_idx, bool) and step_idx <= since_step):
            continue
        if kind == "PLANNER_RESPONSE":
            for call in record.get("tool_calls") or []:
                if not isinstance(call, dict):
                    continue
                if call.get("name") in ("write_file", "edit_file"):
                    args = call.get("args") or {}
                    if isinstance(args, dict):
                        p = antigravity_unwrap_arg(args.get("Path") or args.get("path"))
                        if isinstance(p, str) and p:
                            edits.append(os.path.join(cwd, p))
            content = record.get("content")
            if isinstance(content, str) and DECISION.search(content):
                asked = True
    return last_user, [p for p in edits if os.path.exists(p)], asked


def transcript_edits(path, cwd, since=None, turn_id=None, since_step=None):
    """Read the main session's turn boundary, changed paths and decision request."""
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            records = transcript_records(fh)
            for record in records:
                kind = record.get("type")
                if kind in ("session_meta", "turn_context", "response_item", "event_msg"):
                    return codex_transcript_edits(chain([record], records), cwd, since, turn_id)
                if kind in ("user", "assistant"):
                    return claude_transcript_edits(chain([record], records), cwd)
                if kind in ("USER_INPUT", "PLANNER_RESPONSE", "GENERIC", "SYSTEM_MESSAGE"):
                    return antigravity_transcript_edits(chain([record], records), cwd, since_step=since_step)
    except OSError:
        pass
    return None, [], False


def read_event():
    try:
        return json.load(sys.stdin)
    except ValueError:
        return {}


def load_state(event):
    try:
        return json.load(open(state_file(event.get("session_id", "default")), encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save_state(event, state):
    os.makedirs(STATE_DIR, exist_ok=True)
    json.dump(state, open(state_file(event.get("session_id", "default")), "w", encoding="utf-8"))


def note_size(path):
    """(lines, opening lines, Current work entries) of a main note, or None if unreadable."""
    try:
        lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    except OSError:
        return None
    heads = [i for i, line in enumerate(lines) if line.startswith("## ")]
    opening = heads[0] if heads else len(lines)
    entries = 0
    cw = next((i for i in heads if re.match(r"## +Current work", lines[i])), None)
    if cw is not None:
        end = next((h for h in heads if h > cw), len(lines))
        entries = sum(1 for _ in current_entries(lines[cw + 1:end]))
    return len(lines), opening, entries


def over_budget(path):
    """The parts of a main note that exceed the size budget, as short phrases."""
    size = note_size(path)
    if not size:
        return []
    n, opening, entries = size
    out = []
    if n > BUDGET["lines"]:
        out.append(f"{n} lines (budget {BUDGET['lines']})")
    if opening > BUDGET["opening"]:
        out.append(f"opening {opening} lines ({BUDGET['opening']})")
    if entries > BUDGET["entries"]:
        out.append(f"Current work {entries} entries ({BUDGET['entries']})")
    return out


def consolidation_offer(event):
    """Once a day per topic, when the session's topic note is over budget: a line asking to offer the pass."""
    topic = find_topic(event.get("cwd") or os.getcwd())
    if not topic:
        return None
    note = os.path.join(topic, "research.md")
    over = over_budget(note)
    if not over:
        return None
    f = os.path.join(TOPIC_STATE_DIR, hashlib.sha1(topic.encode("utf-8")).hexdigest()[:16] + ".json")
    try:
        last = json.load(open(f, encoding="utf-8"))["offered"]
    except (OSError, ValueError, KeyError):
        last = 0
    if time.time() - last < OFFER_INTERVAL_S:
        return None
    os.makedirs(TOPIC_STATE_DIR, exist_ok=True)
    json.dump({"offered": time.time(), "topic": topic}, open(f, "w", encoding="utf-8"))
    return (f"AITP: {note} is over its size budget: {', '.join(over)}. At a natural point in this "
            f"session, offer the researcher a consolidation pass ({RULES}, 'The consolidation pass'); "
            "do not start it without their agreement.")


def turn_start(event):
    previous = load_state(event)
    save_state(event, {"start": time.time(), "cwd": event.get("cwd") or os.getcwd()})
    if os.environ.get("AITP_TIDY", "").lower() not in ("off", "0", "false"):
        context = [DECISION_CUE] if previous.get("decision_asked") else []
        offer = consolidation_offer(event)
        if offer:
            context.append(offer)
        if context:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                     "additionalContext": "\n\n".join(context)}}))
    now = time.time()
    for name in os.listdir(STATE_DIR):  # forget turns older than a week
        p = os.path.join(STATE_DIR, name)
        try:
            if now - os.stat(p).st_mtime > 7 * 86400:
                os.remove(p)
        except OSError:
            pass
    return 0


def reply_end(event):
    if os.environ.get("AITP_TIDY", "").lower() in ("off", "0", "false"):
        return 0
    cwd = event.get("cwd") or os.getcwd()
    state = load_state(event)
    start = state.get("start")
    since_step = event["since_step"] if "since_step" in event else state.get("since_step")
    t_user, edited, asked = None, [], False
    if event.get("transcript_path"):
        t_user, edited, asked = transcript_edits(
            event["transcript_path"], cwd, start, event.get("turn_id"), since_step=since_step
        )
    asked = asked or bool(DECISION.search(str(event.get("last_assistant_message") or "")))
    if asked and not state.get("decision_asked"):  # recorded on every stop, continuations included
        state["decision_asked"] = True
        save_state(event, state)
    if event.get("stop_hook_active"):
        return 0
    if start is None:
        start = t_user
    if start is None:
        return 0
    changed, complete = set(), True
    topic = find_topic(cwd)
    if topic:
        files, complete = changed_in(topic, start)
        changed.update(os.path.normpath(os.path.join(topic, rel)) for rel in files)
    for p in edited:
        p = os.path.abspath(p)
        if p in changed:
            continue
        t = find_topic(p)
        if t:
            rel = os.path.relpath(p, t).replace(os.sep, "/")
            if not skipped(rel):
                changed.add(p)
    if not changed:
        return 0
    paths = sorted(changed)
    n = len(paths)
    lines = [f"  - {p}" for p in paths[:LIST_MAX]]
    if n > LIST_MAX:
        lines.append(f"  - … and {n - LIST_MAX} more")
    sizes = []
    for p in paths:
        if os.path.basename(p) == "research.md" and find_topic(p) == os.path.dirname(p):
            over = over_budget(p)
            if over:
                sizes.append(f"  - {p}: {', '.join(over)}")
    size_note = ("Size: these changed main notes are over their budget:\n" + "\n".join(sizes) + "\nDid this "
                 "reply replace passages rather than only add to them? Do not consolidate now; offer the "
                 "consolidation pass to the researcher.\n\n") if sizes else ""
    note = "" if complete else " (the scan stopped at its time budget; the list may be incomplete)"
    reason = (
        f"AITP reply check: this reply changed {n} file(s) in research topics{note}:\n" + "\n".join(lines) + "\n\n"
        + size_note +
        f"Before ending, check these changes against the topic architecture ({RULES}). For each file: is it in "
        "the home its kind and question use (the topic's README map and placement rules), and is it linked "
        "from the research.md passage, or the note, that uses its result? If a thread's state changed, does "
        "its Current work entry say so? If a result's strength changed, do the parent passage and story.md "
        "that use it still agree? " + ("This reply asks the researcher for a decision: does the owning "
        "Current work entry say 'waiting on the researcher'? " if asked else "") +
        "Fix clear misplacements of files this reply created or changed, "
        "within the task's scope. List anything else for the researcher in at most five lines. Never change a "
        "number or conclusion, never delete, and leave frozen copies and other people's files to the "
        "researcher. If everything fits, say in one line: 'architecture check: ok'."
    )
    print(json.dumps({"decision": "block", "reason": reason}))
    return 0


def status(argv):
    hours = 24.0
    if "--hours" in argv:
        i = argv.index("--hours")
        hours = float(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    topic = find_topic(argv[0] if argv else os.getcwd())
    if not topic:
        print("not inside a research topic (no research.md above this folder)")
        return 1
    files, complete = changed_in(topic, time.time() - hours * 3600)
    print(f"{topic}: {len(files)} file(s) changed in the last {hours:g} h" + ("" if complete else " (incomplete scan)"))
    size = note_size(os.path.join(topic, "research.md"))
    if size:
        over = over_budget(os.path.join(topic, "research.md"))
        print(f"research.md: {size[0]} lines, opening {size[1]} lines, {size[2]} Current work entries"
              + (f"; over budget: {', '.join(over)}" if over else "; within budget"))
    for rel in files:
        print(f"  {rel}")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--turn-start"]:
        sys.exit(turn_start(read_event()))
    if args[:1] == ["--status"]:
        sys.exit(status(args[1:]))
    sys.exit(reply_end(read_event()))
