#!/usr/bin/env python3
"""Unit tests for plugins/aitp/skills/aitp-translate/scripts/check_translation.py."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT_PATH = Path(__file__).with_name("check_translation.py")
spec = importlib.util.spec_from_file_location("check_translation", SCRIPT_PATH)
checker = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(checker)


class ChunkValidationTests(unittest.TestCase):
    def test_clean_pair_passes(self) -> None:
        en = [
            {"id": "b0001", "is_def_only": True, "en_tex": r"\newcommand{\QGT}{\mathcal{Q}}"},
            {
                "id": "b0002",
                "is_def_only": False,
                "en_tex": (
                    r"We study a fractional Chern insulator with trace condition "
                    r"$\operatorname{Tr} g = |\Omega|$ in Eq.~\eqref{eq:trace} "
                    r"\cite{Cano2026}.\footnote{See appendix.}"
                ),
            },
        ]
        zh = {
            "b0001": r"\newcommand{\QGT}{\mathcal{Q}}",
            "b0002": (
                r"我们研究满足迹条件 $\operatorname{Tr} g = |\Omega|$ 的分数陈绝缘体，"
                r"见式~\eqref{eq:trace} \cite{Cano2026}。\footnote{见附录。}"
            ),
        }
        errors, warnings = checker.validate_chunks(en, zh)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_modified_def_only_and_missing_label_eqref_fail(self) -> None:
        en = [
            {"id": "b0001", "is_def_only": True, "en_tex": r"\def\foo{1}"},
            {
                "id": "b0002",
                "is_def_only": False,
                "en_tex": r"\begin{equation}\label{eq:a}x=1\end{equation} From Eq.~\eqref{eq:a}.",
            },
        ]
        zh = [
            {"id": "b0001", "zh_tex": r"\def\foo{2}"},
            {"id": "b0002", "zh_tex": r"\begin{equation}x=1\end{equation} 由上式可得。"},
        ]
        errors, _ = checker.validate_chunks(en, zh)
        joined = "\n".join(errors)
        self.assertIn("is_def_only", joined)
        self.assertIn("labels mismatch", joined)
        self.assertIn(r"\eqref mismatch", joined)

    def test_translator_note_citation_smuggling_fails(self) -> None:
        en = [{"id": "b0001", "is_def_only": False, "en_tex": r"The exchange-correlation function is local."}]
        zh = {
            "b0001": (
                r"交换关联函数是局域的。【译注：应为泛函 \cite{hk}】"
            )
        }
        errors, _ = checker.validate_chunks(en, zh)
        self.assertTrue(any("translator note" in e for e in errors))

    def test_omission_ratio_and_ack_exemption(self) -> None:
        long_en = " ".join(["quantum"] * 30)
        en = [
            {"id": "b0001", "is_def_only": False, "en_tex": long_en},
            {"id": "b0002", "is_def_only": False, "en_tex": r"\acknowledgments " + long_en},
        ]
        zh = {
            "b0001": "这是一段过短的译文。",
            "b0002": r"\acknowledgments 致谢：我们感谢合作者。",
        }
        errors, _ = checker.validate_chunks(en, zh)
        self.assertTrue(any(e.startswith("b0001: possible omission") for e in errors))
        self.assertFalse(any(e.startswith("b0002:") for e in errors))

    def test_calque_warning_and_disable_flag(self) -> None:
        en = [{"id": "b0001", "is_def_only": False, "en_tex": "The CF band gap and setback distance."}]
        zh = {"b0001": "CF 能带隙与后退距离以及第 $n^{\\rm th}$ 个轨道。"}
        errors, warnings = checker.validate_chunks(en, zh)
        self.assertEqual(errors, [])
        joined = "\n".join(warnings)
        self.assertIn("能带隙", joined)
        self.assertIn("后退距离", joined)
        self.assertIn("第 $n", joined)

        _, warnings_off = checker.validate_chunks(en, zh, check_calques=False)
        self.assertEqual(warnings_off, [])


class TexLogTests(unittest.TestCase):
    def test_clean_log(self) -> None:
        log = "Output written on paper.pdf (10 pages).\nTranscript written on paper.log.\n"
        errors, warnings = checker.audit_tex_log(log)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_errors_and_warnings(self) -> None:
        log = "\n".join(
            [
                "LaTeX Warning: Reference `eq:missing' on page 2 undefined on input line 10.",
                "LaTeX Warning: Citation `Doe2025' on page 3 undefined on input line 20.",
                "LaTeX Warning: Float too large for page by 18.2pt on input line 40.",
                "Overfull \\hbox (12.3pt too wide) in paragraph at lines 50--52",
            ]
        )
        errors, warnings = checker.audit_tex_log(log)
        self.assertEqual(len(errors), 2)
        self.assertEqual(len(warnings), 2)


class PdfBboxTests(unittest.TestCase):
    def test_detects_real_header_collision_and_ignores_pua_and_same_baseline(self) -> None:
        xml = """<doc>
  <page width="612" height="792">
    <word xMin="50" yMin="50" xMax="100" yMax="62">Title</word>
  </page>
  <page width="612" height="792">
    <word xMin="60" yMin="58" xMax="110" yMax="70">第一讲</word>
    <word xMin="65" yMin="62" xMax="120" yMax="74">其中矩阵</word>
    <word xMin="200" yMin="60" xMax="230" yMax="72">inlineA</word>
    <word xMin="226" yMin="60.5" xMax="260" yMax="72.5">inlineB</word>
    <word xMin="60" yMin="60" xMax="120" yMax="74">\ue001\ue002</word>
  </page>
</doc>"""
        pages, errors, warnings = checker.analyze_bbox_xml(xml)
        self.assertEqual(pages, 2)
        self.assertEqual(len(errors), 1)
        self.assertIn("header-collision", errors[0])
        self.assertEqual(warnings, [])


class MarkdownTests(unittest.TestCase):
    def test_clean_markdown_allows_frac_langle_rangle(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            img = Path(td) / "fig1.png"
            img.write_bytes(b"png")
            md_path = Path(td) / "paper.md"
            md_text = (
                "# 标题\n\n"
                "正文中包含 $\\frac{\\langle \\psi | \\phi \\rangle}{2}$。\n\n"
                "$$\nE = mc^2\n$$\n\n"
                "![图 1](fig1.png)\n\n"
                "这里保留原词。【译注：原文如此】[^1]\n\n"
                "[^1]: 注释内容。\n"
            )
            bilingual = [
                {
                    "id": "b0001",
                    "is_def_only": False,
                    "zh_tex": r"这里保留原词。【译注：原文如此】\footnote{注释内容。}",
                }
            ]
            errors, warnings = checker.audit_markdown(md_text, md_path, bilingual=bilingual)
            self.assertEqual(errors, [])
            self.assertEqual(warnings, [])

    def test_flags_common_markdown_conversion_bugs(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            md_path = Path(td) / "bad.md"
            md_text = (
                "$$\nE = 1\n\n"
                "错误加粗 $**k**$ 与断裂括号 $|\\mathsf{L}\\rangle}$。\n\n"
                "\\section{补充材料}\n\n"
                "作者 Alvarez-Gaum\\'e。\n"
            )
            bilingual = [{"id": "b0001", "is_def_only": False, "zh_tex": "【译注：缺失】"}]
            errors, warnings = checker.audit_markdown(md_text, md_path, bilingual=bilingual)
            joined = "\n".join(errors)
            self.assertIn("Odd number of standalone '$$'", joined)
            self.assertIn("Broken bra/ket", joined)
            self.assertIn("Markdown bold", joined)
            self.assertIn("Unexpanded heading", joined)
            self.assertIn("Translator-note count mismatch", joined)
            self.assertTrue(any("accent" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
