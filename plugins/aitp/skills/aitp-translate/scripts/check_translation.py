#!/usr/bin/env python3
"""Read-only structural and QA checker for aitp-translate outputs.

Subcommands:
  chunks    Validate translated JSON blocks against English source JSON blocks.
  tex-log   Audit a stabilized XeLaTeX/LaTeX .log file for errors and overflows.
  pdf-bbox  Scan a PDF with `pdftotext -bbox` for margin and header collisions.
  markdown  Audit a KaTeX-ready Markdown translation and optional parity map.

Standard library only; Python 3.8 or later.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import urllib.parse
from typing import Dict, List, Optional, Sequence, Tuple

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
ENV_RE = re.compile(r"\\(begin|end)\{([^}]+)\}")
EQ_OPEN_RE = re.compile(r"\\begin\{equation\*?\}|\\be(?![A-Za-z])|\\beq(?![A-Za-z])")
EQ_CLOSE_RE = re.compile(r"\\end\{equation\*?\}|\\ee(?![A-Za-z])|\\eeq(?![A-Za-z])")
DEF_LINE_RE = re.compile(
    r"^\s*\\(?:def|newcommand|renewcommand|providecommand|DeclareMathOperator)\b"
)
ACK_RE = re.compile(
    r"\\(?:section\*\{ACKNOWLEDGMENTS\}|subsection\*\{Acknowledgment\}|acknowledgments\b)",
    re.I,
)
NOTE_RE = re.compile(r"【译注[^】]*】|\[Translator's note:[^\]]*\]")
NOTE_FORBIDDEN_RE = re.compile(
    r"\\(?:label|ref|eqref|cref|Cref|cite|citep|citet|onlinecite|footnote)\b"
)

DEFAULT_CALQUES: Sequence[Tuple[str, str]] = (
    (r"能带隙", "prefer 带隙 or CF 带隙"),
    (r"后退距离", "prefer 间隔距离 for setback distance"),
    (r"电子动能被淬灭", "prefer 电子动能被冻结 (or 被抑制)"),
    (r"世界体积", "prefer 世界体 for worldvolume"),
    (r"埃尔米特", "prefer 厄米 for Hermitian"),
    (r"面积保持", "prefer 保面积 for area-preserving"),
    (r"能量学", "prefer 能量特性 (or 能量机制) for energetics"),
    (r"可靠代理指标", "prefer 可靠表征指标 (or 可靠判据)"),
    (r"第\s*\$[^$]*\\(?:rm|mathrm|text)\b[^$]*th", "prefer 第 $n$ 个"),
    (r"驻留在", "prefer 处于 (e.g., 处于自身 LLL 中)"),
)

PAGE_RE = re.compile(r'<page width="([0-9.]+)" height="([0-9.]+)">(.*?)</page>', re.S)
WORD_RE = re.compile(
    r'<word xMin="([0-9.]+)" yMin="([0-9.]+)" xMax="([0-9.]+)" yMax="([0-9.]+)">([^<]*)</word>'
)


def strip_comment(tex: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in tex.splitlines())


def strip_math_and_cmds(tex: str) -> str:
    s = strip_comment(tex)
    s = re.sub(
        r"\\begin\{equation\*?\}.*?(?:\\end\{equation\*?\}|\\ee(?![A-Za-z]))",
        " ",
        s,
        flags=re.S,
    )
    s = re.sub(
        r"\\be(?![A-Za-z]).*?(?:\\ee(?![A-Za-z])|\\end\{equation\*?\})",
        " ",
        s,
        flags=re.S,
    )
    s = re.sub(r"\\beq(?![A-Za-z]).*?\\eeq(?![A-Za-z])", " ", s, flags=re.S)
    s = re.sub(
        r"\\begin\{(align\*?|eqnarray\*?|gather\*?|multline\*?)\}.*?\\end\{\1\}",
        " ",
        s,
        flags=re.S,
    )
    s = re.sub(r"\\\[.*?\\\]", " ", s, flags=re.S)
    s = re.sub(r"(?<!\\)\$[^$]*(?<!\\)\$", " ", s)
    s = re.sub(r"^\s*\\def\\.*$", " ", s, flags=re.M)
    s = re.sub(
        r"\\(?:label|ref|eqref|cref|Cref|cite|citep|citet|onlinecite|"
        r"includegraphics|resizebox|addcontentsline)(?:\[[^\]]*\])?\{[^}]*\}",
        " ",
        s,
    )
    s = re.sub(r"\\[A-Za-z@]+\*?", " ", s)
    s = re.sub(r"[{}\\~]", " ", s)
    return s


def english_prose_words(tex: str) -> List[str]:
    return re.findall(r"\b[A-Za-z]{2,}\b", strip_math_and_cmds(tex))


def extract_checks(tex: str) -> Dict[str, object]:
    code = strip_comment(tex)
    code_nodef = "\n".join(line for line in code.splitlines() if not DEF_LINE_RE.match(line))
    labels = sorted(set(re.findall(r"\\label\{([^}]+)\}", code_nodef)))
    refs = Counter(re.findall(r"\\ref\{([^}]+)\}", code_nodef))
    eqrefs = Counter(re.findall(r"\\eqref\{([^}]+)\}", code_nodef))
    crefs = Counter(re.findall(r"\\(?:c|C)ref\{([^}]+)\}", code_nodef))
    cites = sorted(
        set(
            re.findall(
                r"\\(?:cite|citep|citet|onlinecite)(?:\[[^\]]*\])?\{([^}]+)\}",
                code_nodef,
            )
        )
    )
    fn_count = len(re.findall(r"\\footnote\b", code_nodef))
    figs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", code_nodef)
    eq_open = len(EQ_OPEN_RE.findall(code_nodef))
    eq_close = len(EQ_CLOSE_RE.findall(code_nodef))
    dollars = len(re.findall(r"(?<!\\)\$", code_nodef))
    code_nobr = re.sub(r"\\[{}]", "", code_nodef)
    brace_diff = code_nobr.count("{") - code_nobr.count("}")

    env_stack: List[str] = []
    env_err: Optional[str] = None
    for m in ENV_RE.finditer(code_nodef):
        kind, name = m.group(1), m.group(2).strip()
        if name in ("equation", "equation*"):
            continue
        if kind == "begin":
            env_stack.append(name)
        else:
            if not env_stack or env_stack[-1] != name:
                env_err = f"mismatched \\end{{{name}}} (stack={env_stack})"
            else:
                env_stack.pop()
    if env_stack and not env_err:
        env_err = f"unclosed envs={env_stack}"

    return {
        "labels": labels,
        "refs": refs,
        "eqrefs": eqrefs,
        "crefs": crefs,
        "cites": cites,
        "fn_count": fn_count,
        "figs": figs,
        "eq_open": eq_open,
        "eq_close": eq_close,
        "dollars": dollars,
        "brace_diff": brace_diff,
        "env_err": env_err,
    }


def validate_chunks(
    en_records: Sequence[Dict[str, object]],
    zh_data: object,
    *,
    check_calques: bool = True,
    extra_bans: Sequence[str] = (),
) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    if isinstance(zh_data, dict):
        zh_map = zh_data
    elif isinstance(zh_data, list):
        zh_map = {x["id"]: x["zh_tex"] for x in zh_data}
    else:
        return ["Invalid JSON structure for translated chunks"], []

    en_ids = [str(r["id"]) for r in en_records]
    en_id_set = set(en_ids)
    missing = [i for i in en_ids if i not in zh_map]
    extra = [i for i in zh_map if i not in en_id_set]
    if missing:
        errors.append(f"Missing block IDs: {missing}")
    if extra:
        errors.append(f"Extra block IDs: {extra}")

    calque_pats: List[Tuple[re.Pattern[str], str]] = []
    if check_calques:
        calque_pats.extend((re.compile(pat), hint) for pat, hint in DEFAULT_CALQUES)
    calque_pats.extend((re.compile(pat), "custom --ban pattern") for pat in extra_bans)

    for r in en_records:
        bid = str(r["id"])
        if bid not in zh_map:
            continue
        en_tex = str(r["en_tex"])
        zh_tex = zh_map[bid]
        if not isinstance(zh_tex, str) or not zh_tex.strip():
            errors.append(f"{bid}: empty zh_tex")
            continue

        if bool(r.get("is_def_only", False)):
            if zh_tex.strip() != en_tex.strip():
                errors.append(f"{bid}: is_def_only block was modified")
            continue

        ec = extract_checks(en_tex)
        zc = extract_checks(zh_tex)

        if ec["labels"] != zc["labels"]:
            errors.append(f"{bid}: labels mismatch en={ec['labels']} zh={zc['labels']}")
        if ec["refs"] != zc["refs"]:
            errors.append(f"{bid}: \\ref mismatch en={dict(ec['refs'])} zh={dict(zc['refs'])}")
        if ec["eqrefs"] != zc["eqrefs"]:
            errors.append(
                f"{bid}: \\eqref mismatch en={dict(ec['eqrefs'])} zh={dict(zc['eqrefs'])}"
            )
        if ec["crefs"] != zc["crefs"]:
            errors.append(
                f"{bid}: \\cref mismatch en={dict(ec['crefs'])} zh={dict(zc['crefs'])}"
            )
        if ec["cites"] != zc["cites"]:
            errors.append(f"{bid}: \\cite mismatch en={ec['cites']} zh={zc['cites']}")
        if ec["fn_count"] != zc["fn_count"]:
            errors.append(
                f"{bid}: footnote count mismatch en={ec['fn_count']} zh={zc['fn_count']}"
            )
        if ec["figs"] != zc["figs"]:
            errors.append(
                f"{bid}: includegraphics mismatch en={ec['figs']} zh={zc['figs']}"
            )
        if ec["eq_open"] != zc["eq_open"] or ec["eq_close"] != zc["eq_close"]:
            errors.append(
                f"{bid}: eq delimiters mismatch "
                f"en=({ec['eq_open']},{ec['eq_close']}) zh=({zc['eq_open']},{zc['eq_close']})"
            )
        if int(zc["dollars"]) % 2 != 0:
            errors.append(f"{bid}: odd number of unescaped '$' ({zc['dollars']})")
        if int(zc["brace_diff"]) != 0:
            errors.append(f"{bid}: unbalanced braces diff={zc['brace_diff']}")
        if zc["env_err"]:
            errors.append(f"{bid}: env error: {zc['env_err']}")

        for note in NOTE_RE.findall(zh_tex):
            bad = NOTE_FORBIDDEN_RE.findall(note)
            if bad:
                errors.append(f"{bid}: forbidden LaTeX command inside translator note: {bad}")

        en_words = english_prose_words(en_tex)
        zh_cjk = len(CJK_RE.findall(zh_tex))
        is_titlepage = r"\begin{titlepage}" in en_tex
        is_ack = bool(ACK_RE.search(en_tex))

        if len(en_words) >= 6 and zh_cjk == 0 and not is_titlepage:
            errors.append(f"{bid}: {len(en_words)} English prose words but 0 CJK chars")
        if len(en_words) >= 25 and not is_titlepage and not is_ack:
            ratio = zh_cjk / len(en_words)
            if ratio < 1.05:
                errors.append(
                    f"{bid}: possible omission (cjk={zh_cjk}, en_words={len(en_words)}, "
                    f"ratio={ratio:.2f} < 1.05)"
                )
            elif ratio < 1.25:
                warnings.append(
                    f"{bid}: low cjk/en_word ratio={ratio:.2f} "
                    f"(cjk={zh_cjk}, en_words={len(en_words)})"
                )
        if not is_titlepage and not is_ack:
            zh_plain = strip_math_and_cmds(zh_tex)
            eng_runs = re.findall(r"(?:\b[A-Za-z]{2,}\b[\s,;:\-']*){9,}", zh_plain)
            if eng_runs:
                warnings.append(f"{bid}: long English run in zh_tex: {eng_runs[0][:80]!r}")

        zh_prose = strip_math_and_cmds(zh_tex)
        for pat, hint in calque_pats:
            # Check raw zh_tex when the pattern explicitly inspects inline math (e.g. $n^{\rm th}$).
            hay = zh_tex if r"\$" in pat.pattern else zh_prose
            m = pat.search(hay)
            if m:
                warnings.append(f"{bid}: calque/banned term {m.group(0)!r} ({hint})")

    return errors, warnings


def audit_tex_log(text: str) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    for line in text.splitlines():
        if line.startswith("! "):
            errors.append(f"fatal: {line}")
        elif re.search(r"Reference [`'].*?' .*undefined", line):
            errors.append(f"undefined-ref: {line.strip()}")
        elif re.search(r"Citation [`'].*?' .*undefined", line):
            errors.append(f"undefined-cite: {line.strip()}")
        elif "Missing character:" in line:
            errors.append(f"missing-char: {line.strip()}")
        elif "Float too large for page" in line:
            warnings.append(f"float-overflow: {line.strip()}")
        elif "has been already used, duplicate ignored" in line:
            warnings.append(f"duplicate-dest: {line.strip()}")
        elif "Overfull \\hbox" in line:
            warnings.append(f"overfull-hbox: {line.strip()}")
        elif "Overfull \\vbox" in line:
            warnings.append(f"overfull-vbox: {line.strip()}")
    return errors, warnings


def _is_pua_only(text: str) -> bool:
    return all(0xE000 <= ord(c) <= 0xF8FF or c.isspace() for c in text)


def analyze_bbox_xml(xml: str) -> Tuple[int, List[str], List[str]]:
    pages = PAGE_RE.findall(xml)
    errors: List[str] = []
    warnings: List[str] = []
    for pno, (w_s, h_s, pbody) in enumerate(pages, 1):
        pw, ph = float(w_s), float(h_s)
        words: List[Tuple[float, float, float, float, str]] = []
        for x1, y1, x2, y2, txt in WORD_RE.findall(pbody):
            if not txt.strip() or _is_pua_only(txt):
                continue
            x1f, y1f, x2f, y2f = float(x1), float(y1), float(x2), float(y2)
            words.append((x1f, y1f, x2f, y2f, txt))
            if x1f < 20 or x2f > pw - 20 or y1f < 15 or y2f > ph - 15:
                warnings.append(
                    f"p.{pno} margin: {txt!r} box=({x1f:.1f},{y1f:.1f},{x2f:.1f},{y2f:.1f}) "
                    f"page=({pw:.0f}x{ph:.0f})"
                )

        if pno <= 1:
            continue
        header_words = [w for w in words if w[3] < 85 and w[1] < 70]
        if not header_words:
            continue
        for i in range(len(words)):
            x1a, y1a, x2a, y2a, ta = words[i]
            ha = y2a - y1a
            mid_ya = (y1a + y2a) / 2.0
            for j in range(i + 1, len(words)):
                x1b, y1b, x2b, y2b, tb = words[j]
                if len(ta) < 2 or len(tb) < 2:
                    continue
                mid_yb = (y1b + y2b) / 2.0
                # Ignore words on essentially the same baseline (inline Latin/math adjacency).
                if abs(mid_ya - mid_yb) <= 1.5:
                    continue
                ox = min(x2a, x2b) - max(x1a, x1b)
                oy = min(y2a, y2b) - max(y1a, y1b)
                hb = y2b - y1b
                min_h = min(ha, hb)
                if min_h <= 0:
                    continue
                if ox > 2.0 and oy > 0.35 * min_h and max(y1a, y1b) < 90:
                    errors.append(
                        f"p.{pno} header-collision: {ta!r} (y={y1a:.1f}-{y2a:.1f}) vs "
                        f"{tb!r} (y={y1b:.1f}-{y2b:.1f}) ox={ox:.1f} oy={oy:.1f}"
                    )
                elif ox > 8.0 and oy > 0.55 * min_h:
                    warnings.append(
                        f"p.{pno} text-overlap: {ta!r} (y={y1a:.1f}-{y2a:.1f}) vs "
                        f"{tb!r} (y={y1b:.1f}-{y2b:.1f}) ox={ox:.1f} oy={oy:.1f}"
                    )
    return len(pages), errors, warnings


def _find_broken_ket_in_math(math_span: str) -> int:
    """Count \\rangle} delimiters not closing an earlier unclosed brace in the span."""
    count = 0
    for m in re.finditer(r"\\rangle\}", math_span):
        # Count net open braces before \rangle} inside this math span (skipping escaped braces).
        prefix = re.sub(r"\\[{}]", "", math_span[: m.start()])
        if prefix.count("{") <= prefix.count("}"):
            count += 1
    count += len(re.findall(r"\{\\langle(?![^{}]*\\rangle\})", math_span))
    return count


def audit_markdown(
    md_text: str,
    md_path: Path,
    bilingual: Optional[Sequence[Dict[str, object]]] = None,
) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []

    # Strip fenced code blocks so documentation snippets do not trigger false positives.
    body = re.sub(r"^(```|~~~)[^\n]*\n.*?^\1[^\n]*$", "", md_text, flags=re.M | re.S)

    dd_count = len(re.findall(r"(?m)^\$\$\s*$", body))
    if dd_count % 2 != 0:
        errors.append(f"Odd number of standalone '$$' delimiters ({dd_count})")

    # Gather math spans to check broken bra/ket braces and bold formatting inside inline math.
    broken_ket = 0
    for m in re.finditer(r"\$\$(.*?)\$\$", body, flags=re.S):
        broken_ket += _find_broken_ket_in_math(m.group(1))
    no_disp = re.sub(r"\$\$.*?\$\$", " ", body, flags=re.S)
    bold_in_math = 0
    for m in re.finditer(r"(?<!\\)(?<!\$)\$(?!\$)([^$\n]+)(?<!\\)(?<!\$)\$(?!\$)", no_disp):
        span = m.group(1)
        broken_ket += _find_broken_ket_in_math(span)
        if re.search(r"\*\*[^*\n]+\*\*", span):
            bold_in_math += 1
    if broken_ket:
        errors.append(f"Broken bra/ket brace delimiter(s): {broken_ket}")
    if bold_in_math:
        errors.append(f"Markdown bold (**...**) inside inline math span(s): {bold_in_math}")

    no_any_math = re.sub(r"(?<!\\)\$[^$\n]+(?<!\\)\$", " ", no_disp)
    raw_sec = re.findall(r"\\(?:part|section|subsection|subsubsection)\*?", no_any_math)
    if raw_sec:
        errors.append(f"Unexpanded heading macro(s) outside math: {sorted(set(raw_sec))}")
    stray = re.findall(
        r"\\(?:cref|Cref|ref|eqref|cite|citep|citet|onlinecite|footnote|"
        r"urlprefix|doibase|href@noop|begin|end)\b",
        no_any_math,
    )
    if stray:
        errors.append(f"Stray LaTeX macro(s) outside math: {sorted(set(stray))}")
    raw_acc = re.findall(r"\\['\"`^~v=]\{?[A-Za-z]\}?", no_any_math)
    if raw_acc:
        warnings.append(f"Raw LaTeX accent(s) outside math: {sorted(set(raw_acc))[:10]}")

    for target in re.findall(r"!\[[^\]]*\]\((<[^>]+>|[^)\s]+)", body):
        raw = target[1:-1] if target.startswith("<") and target.endswith(">") else target
        if raw.startswith(("http://", "https://", "data:")):
            continue
        decoded = urllib.parse.unquote(raw.split("#", 1)[0])
        candidate = Path(decoded)
        if not candidate.is_absolute():
            candidate = md_path.parent / candidate
        if not candidate.exists():
            errors.append(f"Missing image asset: {raw}")

    if bilingual is not None:
        active = [b for b in bilingual if not bool(b.get("is_def_only", False))]
        notes_src = sum(len(NOTE_RE.findall(str(b.get("zh_tex", "")))) for b in active)
        notes_md = len(NOTE_RE.findall(body))
        if notes_md != notes_src:
            errors.append(f"Translator-note count mismatch: md={notes_md} src={notes_src}")
        fn_src = sum(str(b.get("zh_tex", "")).count(r"\footnote{") for b in active)
        fn_md = len(re.findall(r"(?m)^\[\^\d+\]:", body))
        if fn_md != fn_src:
            errors.append(f"Footnote definition mismatch: md={fn_md} src={fn_src}")

    return errors, warnings


def _report_and_exit(errors: Sequence[str], warnings: Sequence[str], strict: bool, summary: str) -> int:
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print(f"{summary} | {len(errors)} error(s) | {len(warnings)} warning(s)")
    if errors or (strict and warnings):
        return 1
    return 0


def cmd_chunks(args: argparse.Namespace) -> int:
    en_records = json.loads(Path(args.en_json).read_text(encoding="utf-8"))
    zh_data = json.loads(Path(args.zh_json).read_text(encoding="utf-8"))
    errors, warnings = validate_chunks(
        en_records,
        zh_data,
        check_calques=not args.no_calques,
        extra_bans=args.ban or (),
    )
    return _report_and_exit(errors, warnings, args.strict, f"CHUNKS: {len(en_records)} block(s)")


def cmd_tex_log(args: argparse.Namespace) -> int:
    text = Path(args.log_file).read_text(encoding="utf-8", errors="replace")
    errors, warnings = audit_tex_log(text)
    return _report_and_exit(errors, warnings, args.strict, f"TEX-LOG: {Path(args.log_file).name}")


def cmd_pdf_bbox(args: argparse.Namespace) -> int:
    pdf_path = Path(args.pdf_file)
    pdftotext = shutil.which("pdftotext")
    if not pdftotext:
        msg = "pdftotext not found on PATH; skipping pdf-bbox scan."
        if args.require_pdftotext:
            print(f"ERROR: {msg}")
            return 1
        print(f"SKIP: {msg}")
        return 0
    res = subprocess.run(
        [pdftotext, "-bbox", str(pdf_path), "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    pages, errors, warnings = analyze_bbox_xml(res.stdout)
    return _report_and_exit(errors, warnings, args.strict, f"PDF-BBOX: {pdf_path.name} ({pages} pp)")


def cmd_markdown(args: argparse.Namespace) -> int:
    md_path = Path(args.md_file)
    md_text = md_path.read_text(encoding="utf-8")
    bilingual = None
    if args.bilingual_map:
        bilingual = json.loads(Path(args.bilingual_map).read_text(encoding="utf-8"))
    errors, warnings = audit_markdown(md_text, md_path, bilingual=bilingual)
    return _report_and_exit(errors, warnings, args.strict, f"MARKDOWN: {md_path.name}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Structural and QA checker for aitp-translate.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_chunks = sub.add_parser("chunks", help="Validate translated chunk JSON against source JSON.")
    p_chunks.add_argument("en_json")
    p_chunks.add_argument("zh_json")
    p_chunks.add_argument("--no-calques", action="store_true", help="Disable default Chinese calque warnings.")
    p_chunks.add_argument("--ban", action="append", default=[], help="Extra regex to flag (repeatable).")
    p_chunks.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors.")
    p_chunks.set_defaults(func=cmd_chunks)

    p_log = sub.add_parser("tex-log", help="Audit a XeLaTeX/LaTeX .log file.")
    p_log.add_argument("log_file")
    p_log.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors.")
    p_log.set_defaults(func=cmd_tex_log)

    p_bbox = sub.add_parser("pdf-bbox", help="Scan PDF bounding boxes via pdftotext -bbox.")
    p_bbox.add_argument("pdf_file")
    p_bbox.add_argument("--require-pdftotext", action="store_true", help="Fail if pdftotext is absent.")
    p_bbox.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors.")
    p_bbox.set_defaults(func=cmd_pdf_bbox)

    p_md = sub.add_parser("markdown", help="Audit a KaTeX-ready Markdown translation.")
    p_md.add_argument("md_file")
    p_md.add_argument("--bilingual-map", help="Optional bilingual_map.json for note/footnote parity.")
    p_md.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors.")
    p_md.set_defaults(func=cmd_markdown)

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
