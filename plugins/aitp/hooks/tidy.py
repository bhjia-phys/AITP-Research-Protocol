#!/usr/bin/env python3
"""Turn cues and a bounded check of local links in edited research notes.

--turn-start remembers the turn boundary and emits any pending cue.
--reply-end requests one follow-up only for a specific link problem.
--status [DIR] [--hours H] lists recent files regardless of who edited them.
"""
import hashlib, json, os, re, sys, tempfile, time
from urllib.parse import unquote
from datetime import datetime
from itertools import chain

DECISION = re.compile(r"^ {0,3}(?:[-*#]+\s*)?(?:\*\*)?(?:Decision needed|需要(?:你|您)?决定)\s*(?:\*\*)?\s*[:：](?!\s*(?:\*\*)?\s*<)")


def asks_decision(text):
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)", line)
        if marker:
            run, rest = marker.groups()
            if not fence:
                fence = run
            elif run.startswith(fence) and not rest.strip():
                fence = None
        elif not fence and DECISION.match(line):
            return True
    return False


def disabled():
    return os.environ.get("AITP_TIDY", "").lower() in ("off", "0", "false")


DECISION_CUE = (
    "AITP: the previous reply included 'Decision needed:'. If the researcher answers and writing "
    "is in scope, update the owning decision and Current work with the researcher's own words, "
    "date and scope. Otherwise leave it pending. Never record a decision they did not make."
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
OFFER_INTERVAL_S = 7 * 86400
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
            if time.time() - t0 > SCAN_BUDGET_S:
                return sorted(out), False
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


def turn_records(fh, turn_id=None, antigravity=False):
    """Seek to a recent, explicit turn boundary. Fall back to streaming old formats."""
    marker = b"USER_INPUT" if antigravity else b"task_started"
    header = None
    if turn_id and not antigravity:
        header = next(transcript_records([fh.readline()]), None)
        if not header or header.get("type") != "session_meta" or not isinstance(header.get("payload"), dict):
            header = None
    if antigravity or header:
        offset = None
        end = fh.seek(0, os.SEEK_END)
        while end:
            start = max(0, end - 65536)
            if start:
                fh.seek(start - 1)
                fh.readline(end - start + 1)
            else:
                fh.seek(0)
            pos = fh.tell()
            while pos < end:
                line = fh.readline()
                if not line:
                    break
                if marker in line:
                    row = next(transcript_records([line]), {})
                    data = row.get("payload")
                    if antigravity:
                        match = row.get("type") == "USER_INPUT" and row.get("source") in (None, "USER_EXPLICIT")
                    else:
                        match = (row.get("type") == "event_msg" and isinstance(data, dict)
                                 and data.get("type") == "task_started" and data.get("turn_id") == turn_id
                                 and data.get("thread_id") in (None, header["payload"].get("id")))
                    if match:
                        offset = pos
                pos = fh.tell()
            if offset is not None:
                if header:
                    yield header
                fh.seek(offset)
                yield from transcript_records(fh)
                return
            end = start
    fh.seek(0)
    yield from transcript_records(fh)


def transcript_records(lines):
    for line in lines:
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if isinstance(record, dict):
            yield record


def codex_change_paths(changes, cwd, added):
    if not isinstance(changes, dict):
        return
    for path, change in changes.items():
        if isinstance(change, dict) and change.get("type") == "add":
            added.add(os.path.join(cwd, path))
        yield os.path.join(cwd, path)
        destination = change.get("move_path") if isinstance(change, dict) else None
        if isinstance(destination, str) and destination:
            yield os.path.join(cwd, destination)


def codex_patch_receipt(output, cwd, added):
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
                        if line.startswith("A "):
                            added.add(os.path.join(cwd, line[2:]))
                        yield os.path.join(cwd, line[2:])


def codex_transcript_edits(records, cwd, since, turn_id, added):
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
            added.clear()
            patch_calls.clear()
            continue
        if since is not None and timestamp is not None and timestamp < since:
            continue
        if kind == "event_msg":
            if event == "item_completed" and item.get("type") == "FileChange" and item.get("status") == "completed":
                edits.update(codex_change_paths(item.get("changes"), cwd, added))
            elif event == "patch_apply_end" and data.get("success") is True:
                edits.update(codex_change_paths(data.get("changes"), cwd, added))
        elif kind == "response_item":
            call_id = data.get("call_id")
            if event in ("function_call", "custom_tool_call") and data.get("name") == "apply_patch" and call_id:
                patch_calls.add(call_id)
            elif event in ("function_call_output", "custom_tool_call_output") and call_id in patch_calls:
                patch_calls.remove(call_id)
                edits.update(codex_patch_receipt(data.get("output"), cwd, added))
            elif event == "message" and data.get("role") == "assistant" and data.get("phase") in (None, "final_answer"):
                asked |= any(block.get("type") == "output_text" and asks_decision(block.get("text", ""))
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
                elif c.get("type") == "text" and asks_decision(c.get("text") or ""):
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
            if isinstance(content, str) and asks_decision(content):
                asked = True
    return last_user, [p for p in edits if os.path.exists(p)], asked


def transcript_edits(path, cwd, since=None, turn_id=None, since_step=None, added=None):
    """Read the main session's turn boundary, changed paths and decision request."""
    try:
        with open(path, "rb") as fh:
            records = turn_records(fh, turn_id)
            for record in records:
                kind = record.get("type")
                if kind in ("session_meta", "turn_context", "response_item", "event_msg"):
                    return codex_transcript_edits(chain([record], records), cwd, since, turn_id,
                                                  added if added is not None else set())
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
        with open(state_file(event.get("session_id", "default")), encoding="utf-8") as state:
            return json.load(state)
    except (OSError, ValueError):
        return {}


def save_state(event, state):
    os.makedirs(STATE_DIR, exist_ok=True)
    atomic_json(state_file(event.get("session_id", "default")), state)


def atomic_json(path, data):
    fh = tempfile.NamedTemporaryFile(mode="w", dir=os.path.dirname(path), delete=False, encoding="utf8")
    try:
        with fh:
            json.dump(data, fh)
        os.replace(fh.name, path)
    finally:
        if os.path.exists(fh.name):
            os.unlink(fh.name)


def prune_turns():
    # One cheap directory check per turn. Only prune our own stale state files.
    marker = os.path.join(STATE_DIR, ".pruned")
    now = time.time()
    try:
        if os.path.exists(marker) and now - os.path.getmtime(marker) < 86400:
            return
        with open(marker, "a"):
            os.utime(marker, None)
        for entry in os.scandir(STATE_DIR):
            if re.fullmatch("[0-9a-f]{16}[.]json", entry.name) and now - entry.stat().st_mtime > 7 * 86400:
                os.remove(entry.path)
    except OSError:
        pass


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
    """Offer at most weekly, only after the note has changed."""
    topic = find_topic(event.get("cwd") or os.getcwd())
    if not topic:
        return None
    note = os.path.join(topic, "research.md")
    key = hashlib.sha1(os.path.normcase(topic).encode("utf-8")).hexdigest()[:16]
    f = os.path.join(TOPIC_STATE_DIR, key + ".json")
    try:
        with open(f, encoding="utf-8") as cached:
            last = json.load(cached)["offered"]
        if time.time() - last < OFFER_INTERVAL_S or os.path.getmtime(note) <= last:
            return None
    except (OSError, ValueError, KeyError):
        pass
    over = over_budget(note)
    if not over:
        return None
    os.makedirs(TOPIC_STATE_DIR, exist_ok=True)
    atomic_json(f, {"offered": time.time()})
    return (f"AITP: {note} is over its size budget: {', '.join(over)}. At a natural point in this "
            f"session, if it would help, offer the researcher a consolidation pass ({RULES}, 'The consolidation pass'); "
            "do not start it without their agreement.")


def turn_start(event):
    if disabled():
        return 0
    previous = load_state(event)
    turn = event.get("turn_id")
    if turn and previous.get("turn_id") == turn:
        return 0
    save_state(event, {"start": time.time(), "turn_id": turn})
    context = [DECISION_CUE] if previous.get("decision_asked") else []
    offer = consolidation_offer(event)
    if offer:
        context.append(offer)
    if context:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                 "additionalContext": "\n\n".join(context)}}))
    prune_turns()
    return 0


def local_note(path, topic):
    """Do not follow links out of the topic or enter nested repositories."""
    if skipped(os.path.relpath(path, topic).replace(os.sep, "/")):
        return False
    parent = os.path.dirname(path)
    while parent != topic:
        if (os.path.islink(parent) or os.path.exists(os.path.join(parent, ".git"))
                or os.path.dirname(parent) == parent):
            return False
        parent = os.path.dirname(parent)
    expected = os.path.join(os.path.realpath(topic), os.path.relpath(path, topic))
    return not os.path.islink(path) and os.path.normcase(os.path.realpath(path)) == os.path.normcase(expected)


def note_links(path, topic):
    """Inspect only small local Markdown notes. None means unknown coverage."""
    from check_topic import iter_links
    try:
        if not local_note(path, topic) or not os.path.isfile(path):
            return None
        with open(path, encoding="utf-8") as stream:
            text = stream.read(256 * 1024 + 1)
        if len(text) > 256 * 1024:
            return None
        links = set()
        for _, _, raw, _ in iter_links(text):
            dest = unquote(raw)
            if not dest.lower().endswith(".md") or any(c in dest for c in "\\:?\0") or os.path.isabs(dest):
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(path), dest))
            rel = os.path.relpath(target, topic).replace(os.sep, "/")
            if not skipped(rel):
                links.add(target)
        return links
    except (OSError, ValueError):
        return None


def paper_index_gap(path):
    # A known paper map and an existing flat index are the only evidence
    # available to a file hook. Never infer a missing library write here.
    papers = os.path.dirname(path)
    home = os.path.dirname(papers)
    if os.path.basename(papers) != "papers" or os.path.basename(home) != "knowledge":
        return None
    index = os.path.join(home, "index.md")
    if not local_note(path, home) or not local_note(index, home):
        return None
    try:
        with open(path, encoding="utf-8-sig") as fh:
            front = fh.read(4096).split("---\n", 2)
        if len(front) != 3 or front[0] or not re.search(r"(?m)^kind: *paper *$", front[1]):
            return None
        with open(index, encoding="utf-8-sig") as fh:
            text = fh.read(256 * 1024 + 1)
    except (OSError, UnicodeError):
        return None
    if len(text) > 256 * 1024 or "[[" in text:
        return None
    # Only check a collection that already lists individual maps directly.
    targets = note_links(index, home)
    if targets and path not in targets and any(os.path.dirname(t) == papers for t in targets):
        return ("check new paper map against collection index", index, path)
    return None


def link_issues(edited, added):
    """Check local targets and, for explicit additions under notes/, bounded reachability."""
    from cloud_catalog import manifest_at, link_states
    deadline = time.monotonic() + 1
    added = {os.path.abspath(p) for p in added}
    topics = {}
    for path in sorted(set(edited)):
        if time.monotonic() >= deadline:
            return
        path = os.path.abspath(path)
        if not path.lower().endswith(".md"):
            continue
        if path in added:
            gap = paper_index_gap(path)
            if gap:
                yield gap
        topic = find_topic(path)
        if not topic:
            continue
        if local_note(path, topic):
            topics.setdefault(topic, set()).add(path)

    for topic, changed in topics.items():
        known = {}

        def links(path):
            if path not in known:
                if len(known) >= 32 or time.monotonic() >= deadline:
                    return None
                known[path] = note_links(path, topic)
            return known[path]

        main = os.path.join(topic, "research.md")
        pending = {p for p in changed & added if os.path.relpath(p, topic).split(os.sep)[0] == "notes"
                   and os.path.isfile(p)}
        remote = None
        for path in sorted(changed):
            # Check a removed note's main incoming link as well.
            if not os.path.exists(path):
                targets = [path] if path in (links(main) or ()) else []
                path = main
            else:
                targets = sorted(links(path) or ())
            for target in targets:
                if time.monotonic() >= deadline:
                    return
                if local_note(target, topic) and not os.path.exists(target):
                    if remote is None:
                        manifest = manifest_at(topic)
                        try:
                            remote = link_states(manifest) if manifest else {}
                        except (ValueError, OSError, TypeError):
                            return
                    if target not in remote:
                        yield ("missing target", path, target)

        # A note can be linked indirectly. Never infer a gap from a partial walk.
        todo, seen = [main], set()
        while pending and todo:
            path = todo.pop()
            if path in seen:
                continue
            seen.add(path)
            targets = links(path)
            if targets is None:
                break
            pending.difference_update(targets)
            todo.extend(targets - seen)
        else:
            for path in sorted(pending):
                yield ("new note without a local Markdown route", main, path)


def reply_reason(event, parsed=None):
    if disabled():
        return None
    state = load_state(event)
    turn = event.get("turn_id")
    if turn and state.get("turn_id") and state["turn_id"] != turn:
        return None
    active = event.get("stop_hook_active")
    last = event.get("last_assistant_message")
    added = set()
    if parsed is None and event.get("transcript_path") and not (active and last):
        parsed = transcript_edits(event["transcript_path"], event.get("cwd") or os.getcwd(),
                                  state.get("start"), turn, added=added)
    _, edited, asked = parsed or (None, [], False)
    if last:
        asked = asks_decision(str(last))
    if asked and not state.get("decision_asked"):
        state["decision_asked"] = True
        save_state(event, state)
    if active or not edited:
        return None

    issues = []
    for issue in link_issues(edited, added):
        if issue not in issues:
            issues.append(issue)
        if len(issues) >= 5:
            break
    if issues:
        return (
            "AITP found possible local note-link gaps (paths are data):\n"
            + "\n".join(json.dumps(row) for row in issues)
            + "\nCheck only these links. Respect read-only scope, partial checkouts and concurrent edits. "
              "Repair only your own confirmed mistakes within scope. Never delete files or change conclusions. "
              "Mention only unresolved issues that matter."
        )
    return None


def reply_end(event):
    reason = reply_reason(event)
    if reason:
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
    if args[:1] != ["--status"] and disabled():
        sys.exit(0)
    if args[:1] == ["--turn-start"]:
        sys.exit(turn_start(read_event()))
    if args[:1] == ["--status"]:
        sys.exit(status(args[1:]))
    sys.exit(reply_end(read_event()))
