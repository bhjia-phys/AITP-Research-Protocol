#!/usr/bin/env python3
"""Synthetic controls for check_topic.py and move_notes.py.

Builds a small generic topic with known defects in a temporary folder, then checks
that each defect is reported, that moves rewrite exactly the expected links, and that
unsafe moves are refused. Run: python3 test_topic_tools.py   (no arguments, no network)
"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, "check_topic.py")
MOVE = os.path.join(HERE, "move_notes.py")

FILES = {
    "knowledge/index.md": "# Index\n\n- [Gate](../topics/fam/branch/gate.md#the-gate) and [family](../topics/fam/research.md)\n",
    "topics/fam/README.md": "# Map\n\n[Main](research.md), [branch](branch/research.md), [shared](notes/shared.md),\n[long](notes/long%20name.md), [anchors](notes/anchors.md).\n",
    "topics/fam/research.md": (
        "# Family question\n\nOpening.\n\n## Current work\n\n- **Shared thread** — active · 2026-03-01. Next: a check.\n"
        "- **Branch → [branch](branch/research.md#current-work)** — contributes a bound under its stated limit.\n"
        "- **Glued date** — waiting on run · updated2026-03-02.\n\n"
        "## Account\n\nSee [knowledge](../../knowledge/index.md), [section](notes/shared.md#section-one) and [gate](branch/gate.md).\n"),
    "topics/fam/notes/shared.md": "# Shared\n\n## Section one\n\nUses [the gate](../branch/gate.md).\n",
    "topics/fam/notes/long name.md": "# Long name\n\nBack to [main](../research.md).\n",
    "topics/fam/notes/orphan.md": "# Orphan\n\nNobody links here.\n",
    "topics/fam/branch/research.md": (
        "# Branch question\r\n\r\n[Parent](../research.md).\r\n\r\n## Current work\r\n\r\n- **Bound** — active. No date given.\r\n\r\n"
        "## Account\r\n\r\nThe [gate](gate.md#the-gate), a [missing anchor](../notes/shared.md#no-such-section),\r\n"
        "a [missing file](missing.md), the [long note](../notes/long%20name.md) and `[x](nowhere.md)` in code.\r\n"
        "Math like [t^{M-m}](1-t) is not a link.\r\n\r\n```\r\n[quoted](elsewhere.md)\r\n```\r\n"),
    "topics/fam/branch/gate.md": "# Gate note\n\n## The gate\n\nParent [main](../research.md); data in [run](data/run.json).\n",
    "topics/fam/branch/data/run.json": "{}\n",
    "topics/fam/branch/tool.py": "print('at a topic root')\n",
    "topics/fam/branch/code/emit.py": "REF = 'branch/gate.md#the-gate'\n",
    "topics/fam/reports/r1/before/research.md": "# Frozen\n\n[stale](../../../nowhere.md)\n\n## Current work\n",
    "topics/fam/calculations/run1/research.md": "# Run study\n\n## Current work\n\n- **Done** — concluded · 2026-02-02.\n",
    "topics/fam/calculations/run1/run.py": "pass\n",
    "topics/fam/code/vendor/.git": "gitdir: elsewhere\n",
    "topics/fam/code/vendor/docs/guide.md": "# Guide\n\n(usage)=\n[broken](nope.md) and [ok](#usage)\n",
    "topics/fam/notes/results-backup-20260101/old.md": "# Old copy\n\n[stale](gone.md)\n",
    "topics/fam/notes/anchors.md": "# Anchors\n\n(myst-target)=\n## Mixed Case Heading\n\nSee [myst](#myst-target), [case](#Mixed-Case-Heading) and [main](../research.md).\n",
}


def build(base):
    for rel, text in FILES.items():
        p = os.path.join(base, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    return os.path.join(base, "topics", "fam")


def run(*args):
    r = subprocess.run([sys.executable, "-I", "-B", *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def check(topic, ws, *extra):
    out = os.path.join(os.path.dirname(topic), "check.json")
    code, text = run(CHECK, topic, "--workspace", ws, "--json", out, *extra)
    rep = json.load(open(out, encoding="utf-8"))
    kinds = sorted((f["kind"], re.sub(r":\d+$", "", f["where"]).replace(os.sep, "/")) for f in rep["findings"])
    return code, kinds, rep, text


failures = []


def expect(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)


with tempfile.TemporaryDirectory() as tmp:
    # 1. The checker finds each planted defect and nothing else.
    t1 = build(os.path.join(tmp, "a"))
    ws = os.path.join(tmp, "a", "knowledge")
    code, kinds, rep, text = check(t1, ws, "--frozen", "*-backup-*")
    want = {("broken-link", "branch/research.md"), ("broken-anchor", "branch/research.md"),
            ("root-file", "branch/tool.py"), ("loose-note", "branch/gate.md"),
            ("undated-entry", "branch/research.md"), ("unreached-note", "notes/orphan.md"),
            ("study-note", "calculations/run1/research.md")}
    expect(set(kinds) == want, f"checker reports exactly the planted defects (got {kinds})")
    expect(code == 1, "checker exits 1 when errors exist")
    expect(rep["stats"]["frozen_unresolved"] == 2, "frozen stale links (before/ and the --frozen backup) are counted, not reported")
    expect(rep["stats"]["incoming_links"] == 2, "two incoming links from the knowledge folder are seen")
    expect(rep["stats"]["external_links"] == 1, "one link leaves the topic and resolves")
    expect(rep["stats"]["nested_repositories_skipped"] == 1, "the nested source repository is skipped")
    expect(rep["stats"]["main_notes"] == 2 and rep["stats"]["study_notes"] == 1,
           "the family and branch count as main notes and the run counts as a study")
    expect(not any("results-backup" in w for _, w in kinds),
           "a --frozen backup folder is treated as frozen")

    concluded = Path(tmp, "concluded")
    concluded.mkdir()
    main_note = concluded / "research.md"
    code, kinds, rep, text = check(str(concluded), ws)
    expect(code == 1 and ("no-main-note", str(concluded).replace(os.sep, "/")) in kinds,
           "an empty topic cannot get a clean report")
    (concluded / "existing.tex").write_text("Established account.\n", encoding="utf-8")
    code, kinds, rep, text = check(str(concluded), ws)
    expect(code == 0 and rep["findings"][0]["level"] == "warning",
           "a populated topic without a Markdown main note reports limited checker coverage")
    missing = Path(tmp, "absent")
    code, kinds, rep, text = check(str(missing), ws)
    expect(code == 1 and rep["findings"][0]["kind"] == "missing-topic", "missing topic is a coverage error")
    main_note.write_text("# Concluded question\n\nThe check closed this thread.\n", encoding="utf-8")
    code, kinds, rep, text = check(str(concluded), ws, "--strict")
    expect(code == 0 and ("no-current-work", "research.md") in kinds,
           "a concluded topic without Current work remains valid in strict mode")
    code, kinds, rep, text = check(str(concluded), str(missing))
    expect(code == 1 and any(k == "missing-workspace" for k, _ in kinds), "missing incoming workspace is a coverage error")
    main_note.write_text("# Question\n\n## Current work\n\n| Thread | Change |\n| --- | --- |\n"
                         "| A | 2026-03-05 |\n| B | Date missing |\n", encoding="utf-8")
    code, kinds, rep, text = check(str(concluded), ws, "--strict")
    expect(code == 1 and [(r["kind"], r["where"]) for r in rep["findings"]] == [("undated-entry", "research.md:8")],
           "strict mode finds the single undated thread at its table row")

    moves = os.path.join(tmp, "moves.tsv")
    with open(moves, "w", encoding="utf-8") as f:
        f.write("branch/gate.md\tbranch/notes/gate.md\tloose note\nnotes/long name.md\tnotes/archive/long name.md\ttest encoding\n")

    # 2. Dry run changes nothing and reports incoming links and code mentions.
    man = os.path.join(tmp, "a-moves.json")
    code, text = run(MOVE, t1, moves, "--manifest", man, "--incoming", str(missing), "--apply")
    expect(code != 0 and "cannot inspect incoming links" in text and not os.path.exists(man)
           and os.path.isfile(os.path.join(t1, "branch", "gate.md")), "unknown incoming scope stops the move before applying")
    before = {p: open(os.path.join(t1, p), "rb").read() for p in ("research.md", "branch/gate.md")}
    code, text = run(MOVE, t1, moves, "--manifest", man, "--incoming", ws)
    m = json.load(open(man, encoding="utf-8"))
    expect(code == 0 and not m["applied"], "dry run succeeds without applying")
    expect(all(open(os.path.join(t1, p), "rb").read() == b for p, b in before.items()), "dry run leaves files unchanged")
    expect(len(m["incoming"]) == 1 and len(m["incoming"][0]["changes"]) == 1, "the incoming knowledge link is reported")
    expect([x["file"].replace(os.sep, "/") for x in m["non_markdown_mentions"]] == ["branch/code/emit.py"],
           "the code string naming the old path is reported")

    # 3. Applying without --rewrite-incoming: internal links fixed, incoming break is detected.
    code, text = run(MOVE, t1, moves, "--manifest", man, "--incoming", ws, "--apply")
    m = json.load(open(man, encoding="utf-8"))
    expect(code == 0 and m["verification"]["passed"], "apply verifies identical moves and link-only edits")
    expect(os.path.isdir(m["backup"]), "backup folder was written")
    g = open(os.path.join(t1, "branch/notes/gate.md"), encoding="utf-8").read()
    expect("](../../research.md)" in g and "](../data/run.json)" in g, "moved note's outgoing links follow its new depth")
    b = open(os.path.join(t1, "branch/research.md"), encoding="utf-8", newline="").read()
    expect("](notes/gate.md#the-gate)" in b and "\r\n" in b and "](../notes/archive/long%20name.md)" in b,
           "inbound link keeps its anchor, %20 style and CRLF line endings")
    expect("`[x](nowhere.md)`" in b and "[quoted](elsewhere.md)" in b, "code spans and fences are untouched")
    expect(open(os.path.join(t1, "branch/code/emit.py")).read() == FILES["topics/fam/branch/code/emit.py"],
           "code file is not edited")
    code, kinds, rep, text = check(t1, ws)
    expect(("incoming-broken", os.path.join(tmp, "a", "knowledge", "index.md").replace(os.sep, "/")) in
           [(k, w) for k, w in kinds], "checker reports the unrewritten incoming link as broken")
    expect(("loose-note", "branch/gate.md") not in kinds, "the loose-note warning is gone after the move")

    # 3b. A manifest and backup kept inside the topic are not mistaken for live material.
    t3 = build(os.path.join(tmp, "c"))
    ws3 = os.path.join(tmp, "c", "knowledge")
    org = os.path.join(t3, "calculations", "organization-test")
    os.makedirs(org)
    man3 = os.path.join(org, "moves.json")
    run(MOVE, t3, moves, "--manifest", man3, "--incoming", ws3)                      # dry run first
    code, text = run(MOVE, t3, moves, "--manifest", man3, "--incoming", ws3, "--apply")
    m3 = json.load(open(man3, encoding="utf-8"))
    expect(code == 0 and m3["verification"]["passed"] and "/before" in m3["backup"].replace(os.sep, "/"),
           "apply with the manifest inside the topic passes and backs up under before/")
    expect(not any(x["file"].startswith("calculations") for x in m3["non_markdown_mentions"]),
           "the earlier dry-run manifest is not reported as a mention of the old path")
    code, kinds, rep, text = check(t3, ws3, "--frozen", "*-backup-*")
    expect(not any("organization-test" in w for _, w in kinds), "the in-topic backup is treated as frozen by the checker")
    expect("rewrite: research.md: branch/gate.md -> branch/notes/gate.md" in run(MOVE, build(os.path.join(tmp, "d")), moves,
           "--manifest", os.path.join(tmp, "d.json"))[1], "the dry run prints each link rewrite")

    # 4. With --rewrite-incoming the outside link is repaired too.
    t2 = build(os.path.join(tmp, "b"))
    ws2 = os.path.join(tmp, "b", "knowledge")
    man2 = os.path.join(tmp, "b-moves.json")
    original_index = Path(ws2, "index.md").read_bytes()
    code, text = run(MOVE, t2, moves, "--manifest", man2, "--incoming", ws2, "--rewrite-incoming", "--apply")
    k = open(os.path.join(ws2, "index.md"), encoding="utf-8").read()
    expect(code == 0 and "../topics/fam/branch/notes/gate.md#the-gate" in k, "incoming link rewritten on request")
    saved = list(Path(tmp, "b-moves-backup", "before", "_outside").rglob("index.md"))
    expect(len(saved) == 1 and saved[0].read_bytes() == original_index, "external backup retains the original bytes")
    code, kinds, rep, text = check(t2, ws2)
    expect(rep["stats"]["incoming_links"] == 2 and not any(x[0].startswith("incoming") for x in kinds),
           "both incoming links resolve after the rewrite")

    # 5. Unsafe moves are refused.
    for line, why in [("reports/r1/before/research.md\tnotes/x.md\t", "a frozen source"),
                      ("notes/shared.md\tresearch.md\t", "an existing destination"),
                      ("notes/none.md\tnotes/y.md\t", "a missing source"),
                      ("notes/shared.md\t../escape.md\t", "a destination outside the topic")]:
        bad = os.path.join(tmp, "bad.tsv")
        open(bad, "w", encoding="utf-8").write(line + "\n")
        code, text = run(MOVE, t2, bad, "--manifest", os.path.join(tmp, "bad.json"))
        expect(code != 0 and "refused" in text, f"refuses a move with {why}")

    # 6. Repeated sources are rejected during preflight, before any move or output.
    duplicate_topic = os.path.join(tmp, "duplicate-topic")
    os.makedirs(duplicate_topic)
    source = os.path.join(duplicate_topic, "a.md")
    source_bytes = b"# Retained source\r\n"
    open(source, "wb").write(source_bytes)
    duplicate_moves = os.path.join(tmp, "duplicate.tsv")
    open(duplicate_moves, "w", encoding="utf-8").write(
        "a.md\tnotes/first.md\tfirst\nnotes/../a.md\tnotes/second.md\tduplicate spelling\n")
    for mode, extra in (("dry", ()), ("apply", ("--apply",))):
        duplicate_manifest = os.path.join(tmp, "duplicate-" + mode + ".json")
        prior_manifest = b'{"retained": "earlier dry run"}\n'
        if extra:
            open(duplicate_manifest, "wb").write(prior_manifest)
        code, text = run(MOVE, duplicate_topic, duplicate_moves, "--manifest", duplicate_manifest, *extra)
        expect(code != 0 and "refused: source repeats" in text,
               f"{mode} rejects normalized duplicate source paths")
        expect(open(source, "rb").read() == source_bytes and
               not os.path.exists(os.path.join(duplicate_topic, "notes")),
               f"{mode} duplicate refusal leaves the source and destinations unchanged")
        expect((open(duplicate_manifest, "rb").read() == prior_manifest if extra
                else not os.path.exists(duplicate_manifest)) and
               not os.path.exists(os.path.splitext(duplicate_manifest)[0] + "-backup"),
               f"{mode} duplicate refusal preserves any manifest and creates no backup")


def check_symlinks(tmp, source_bytes, prior_manifest):
    # 7. Symlinks cannot turn an inside source or destination into an outside path.
    symlink_topic = os.path.join(tmp, "symlink-topic")
    outside = os.path.join(tmp, "outside")
    os.makedirs(symlink_topic)
    os.makedirs(outside)
    inside_source = os.path.join(symlink_topic, "a.md")
    outside_source = os.path.join(outside, "external.md")
    open(inside_source, "wb").write(source_bytes)
    outside_bytes = b"# Outside evidence\n"
    open(outside_source, "wb").write(outside_bytes)
    try:
        os.symlink(outside, os.path.join(symlink_topic, "escape"), target_is_directory=True)
    except OSError as exc:
        if getattr(exc, "winerror", None) == 1314:
            print("SKIP symlink controls: Windows did not grant permission to create a symlink")
            return
        raise
    os.symlink(outside_source, os.path.join(symlink_topic, "outside-source.md"))
    os.symlink(os.path.join(outside, "new.md"), os.path.join(symlink_topic, "outside-destination.md"))
    symlink_moves = os.path.join(tmp, "symlink.tsv")
    for number, (old, new) in enumerate((
            ("escape/external.md", "notes/from-directory.md"),
            ("outside-source.md", "notes/from-file.md"),
            ("a.md", "escape/new.md"),
            ("a.md", "outside-destination.md"))):
        open(symlink_moves, "w", encoding="utf-8").write(f"{old}\t{new}\tsymlink escape\n")
        symlink_manifest = os.path.join(tmp, f"symlink-{number}.json")
        code, text = run(MOVE, symlink_topic, symlink_moves, "--manifest", symlink_manifest, "--apply")
        expect(code != 0 and "resolves outside the topic" in text,
               f"refuses the symlink escape {old} -> {new}")
        expect(open(inside_source, "rb").read() == source_bytes and
               open(outside_source, "rb").read() == outside_bytes and
               os.listdir(outside) == ["external.md"] and
               not os.path.exists(os.path.join(symlink_topic, "notes")) and
               all(os.path.islink(os.path.join(symlink_topic, p)) for p in
                   ("escape", "outside-source.md", "outside-destination.md")),
               f"symlink refusal {number} preserves inside files, outside evidence and symlinks")
        expect(not os.path.exists(symlink_manifest) and
               not os.path.exists(os.path.splitext(symlink_manifest)[0] + "-backup"),
               f"symlink refusal {number} writes no manifest or backup")

    # 8. Aliases inside TOPIC cannot hide repeated sources or colliding destinations.
    for collision in ("source", "destination"):
        alias_topic = os.path.join(tmp, "alias-" + collision)
        os.makedirs(os.path.join(alias_topic, "notes"))
        alias_a = os.path.join(alias_topic, "a.md")
        alias_b = os.path.join(alias_topic, "b.md")
        open(alias_a, "wb").write(source_bytes)
        open(alias_b, "wb").write(outside_bytes)
        alias = os.path.join(alias_topic, "alias")
        os.symlink(alias_topic if collision == "source" else os.path.join(alias_topic, "notes"),
                   alias, target_is_directory=True)
        alias_moves = os.path.join(tmp, "alias-" + collision + ".tsv")
        rows = ("a.md\tnotes/first.md\tfirst\nalias/a.md\tnotes/second.md\taliased source\n"
                if collision == "source" else
                "a.md\tnotes/result.md\tfirst\nb.md\talias/result.md\taliased destination\n")
        open(alias_moves, "w", encoding="utf-8").write(rows)
        for mode, extra in (("dry", ()), ("apply", ("--apply",))):
            alias_manifest = os.path.join(tmp, f"alias-{collision}-{mode}.json")
            if extra:
                open(alias_manifest, "wb").write(prior_manifest)
            code, text = run(MOVE, alias_topic, alias_moves, "--manifest", alias_manifest, *extra)
            reason = "source repeats" if collision == "source" else "destination exists or repeats"
            expect(code != 0 and "refused: " + reason in text,
                   f"{mode} refuses {collision} collisions through an internal directory alias")
            expect(open(alias_a, "rb").read() == source_bytes and
                   open(alias_b, "rb").read() == outside_bytes and
                   not os.listdir(os.path.join(alias_topic, "notes")) and os.path.islink(alias),
                   f"{mode} aliased {collision} refusal preserves both sources, destinations and alias")
            expect((open(alias_manifest, "rb").read() == prior_manifest if extra
                    else not os.path.exists(alias_manifest)) and
                   not os.path.exists(os.path.splitext(alias_manifest)[0] + "-backup"),
                   f"{mode} aliased {collision} refusal preserves any manifest and creates no backup")

with tempfile.TemporaryDirectory() as tmp:
    check_symlinks(tmp, source_bytes, prior_manifest)

    # 9. CLOUD.md at topic root and remote-mirrored links in drive-manifest.json pass cleanly.
    cloud_ws = Path(tmp, "cloud-ws")
    cloud_topic = cloud_ws / "demo-topic"
    cloud_know = cloud_ws / "knowledge"
    cloud_topic.mkdir(parents=True)
    cloud_know.mkdir(parents=True)
    (cloud_topic / "README.md").write_text("# Map\n\n> [CLOUD.md](CLOUD.md) · [research](research.md)\n", encoding="utf-8")
    (cloud_topic / "CLOUD.md").write_text("# Cloud Assets\n\n- `references/paper.pdf`\n", encoding="utf-8")
    (cloud_topic / "research.md").write_text(
        "# Cloud topic\n\n## Current work\n\n- **Run 1** — active · 2026-12-12.\n\n"
        "## Account\n\nSee [paper](references/paper.pdf).\n",
        encoding="utf-8",
    )
    (cloud_know / "index.md").write_text(
        "# Knowledge\n\nSee [raw](../demo-topic/calculations/run1/raw.h5).\n",
        encoding="utf-8",
    )
    (cloud_ws / "drive-manifest.json").write_text(json.dumps({
        "schema_version": 2,
        "drive_backed_paths": ["demo-topic/references/paper.pdf"],
        "files": {
            "demo-topic/calculations/run1/raw.h5": {"tier_status": "remote-only", "drive_id": "demo"}
        },
    }), encoding="utf-8")
    code, kinds, rep, text = check(str(cloud_topic), str(cloud_know), "--strict")
    expect(code == 0 and not kinds and rep["stats"]["remote_mirrored"] == 1
           and rep["stats"]["legacy_declarations"] == 1, "legacy and remote declarations stay distinct")

    for row, kind in [
        ({"tier_status": "local-archive-only", "drive_id": "stale"}, "cloud-archive-only"),
        ({"status": "pending"}, "cloud-pending"),
        ({"tier_status": "remote-only", "role_slice": "absent"}, "cloud-unknown"),
        ({}, "cloud-unknown"),
    ]:
        paths = ["demo-topic/references/paper.pdf", "demo-topic/calculations/run1/raw.h5"]
        (cloud_ws / "drive-manifest.json").write_text(json.dumps({
            "drive_backed_paths": paths, "files": {k: row for k in paths},
        }), encoding="utf-8")
        code, kinds, rep, text = check(str(cloud_topic), str(cloud_know), "--strict")
        expect(code == 1 and rep["stats"]["remote_mirrored"] == 0 and
               [r["kind"] for r in rep["findings"]].count(kind) == 2,
               f"{kind} overrides legacy declarations on incoming and internal links")

    (cloud_ws / "drive-manifest.json").write_text('{"files":', encoding="utf-8")
    code, kinds, rep, text = check(str(cloud_topic), str(cloud_know))
    expect(code == 1 and any(r["kind"] == "cloud-manifest" for r in rep["findings"]),
           "invalid manifest is a coverage error")

print(f"{len(failures)} failure(s)")
sys.exit(1 if failures else 0)
