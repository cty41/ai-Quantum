"""Regression tests for English documents and bilingual fixture contracts."""

import shutil
import tempfile
import unittest
from pathlib import Path

import check_docs as checks


ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name in ("README.md", "README.zh-CN.md", "README.en.md", "AGENTS.md",
                     "llms.txt", "CHANGELOG.md"):
            shutil.copyfile(ROOT / name, self.root / name)
        for folder in ("docs", "skills"):
            shutil.copytree(ROOT / folder, self.root / folder)

    def replace(self, rel, old, new):
        path = self.root / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def test_english_entry_points(self):
        self.assertEqual(checks.check_bilingual(self.root), [])
        for name in ("README.md", "README.en.md", "AGENTS.md"):
            with self.subTest(name=name):
                with (self.root / name).open("a", encoding="utf-8") as page:
                    page.write("中文示例")
                self.assertIn(f"{name} must use English only", checks.check_bilingual(self.root))

    def test_missing_english_home(self):
        (self.root / "README.md").unlink()
        self.assertTrue(checks.check_bilingual(self.root))

    def test_anchor_order(self):
        self.replace("README.zh-CN.md", 'id="status"', 'id="quick-start"')
        self.assertIn("anchors differ", str(checks.check_bilingual(self.root)))

    def test_old_section_link(self):
        self.replace("README.en.md", "README.md#purpose", "README.md#misc")
        self.assertIn("legacy", str(checks.check_bilingual(self.root)))

    def test_version(self):
        self.replace("docs/strategy.md", "Version: 2026-11-27", "Version: 2026-11-14")
        self.assertIn("version", str(checks.check_bilingual(self.root)))

    def test_missing_evidence_field(self):
        self.replace("docs/evidence-contract.md", "Retrieved at", "Removed")
        self.assertIn("Retrieved at", str(checks.check_required_phrases(self.root)))

    def test_pre_open_negation(self):
        self.replace("skills/pre-open-overnight-risk-check/output-template.md",
                     "Never infer that", "Infer that")
        self.assertIn("prohibition", str(checks.check_required_phrases(self.root)))

    def test_four_descriptions_need_both_languages(self):
        self.assertEqual(checks.check_yaml_and_skills(self.root), [])
        for skill, cues in checks.SKILL_CUES.items():
            path = self.root / "skills" / skill / "SKILL.md"
            original = path.read_text(encoding="utf-8")
            for cue in cues:
                with self.subTest(skill=skill, cue=cue):
                    lines = original.splitlines()
                    for i, line in enumerate(lines):
                        if line.startswith("description:"):
                            lines[i] = line.lower().replace(cue, "")
                    path.write_text("\n".join(lines), encoding="utf-8")
                    self.assertIn("missing cue", str(checks.check_yaml_and_skills(self.root)))
            path.write_text(original, encoding="utf-8")

    def test_markers_and_pre_open_status(self):
        self.assertEqual(checks.check_fixtures(self.root), [])
        self.replace("docs/examples/synthetic/02-missing-financing.md", "synthetic: true", "")
        self.replace("skills/pre-open-overnight-risk-check/examples/acceptance/08-board-failure-incomplete.md",
                     "Conclusion: check incomplete", "Conclusion: complete")
        errors = str(checks.check_fixtures(self.root))
        self.assertIn("missing synthetic", errors)
        self.assertIn("inconsistent pre-open conclusion", errors)

    def test_bilingual_labels_and_false_passes(self):
        path = self.root / "docs/examples/synthetic/02-missing-financing.md"
        data, english = checks.frontmatter(path.read_text(encoding="utf-8"))
        chinese = """- 数据结论：检查不完整
- 结构结论：本次未评估结构
- 执行结论：检查不完整
- 总结论：检查不完整"""
        for language, body, passed in (
            ("zh", chinese, "总结论：结构尚可，可继续观察"),
            ("en", english, "Overall: the written plan is executable under current rules"),
        ):
            with self.subTest(language=language):
                self.assertEqual(checks.fixture_problems("valid", data, body), [])
                translated = {k: checks.ENGLISH.get(v, v) for k, v in data.items()}
                self.assertEqual(checks.fixture_problems("valid", translated, body), [])
                errors = checks.fixture_problems("hidden pass", data, passed + "\n" + body)
                self.assertIn("claims a pass", str(errors))
                errors = checks.fixture_problems("bad", dict(data, expects_overall="unknown"), body)
                self.assertIn("overall label", str(errors))

    def test_privacy_both_languages(self):
        for line in ("Account ID: 123456", "总资金：100000", "Portfolio weight: 40%"):
            self.assertTrue(any(pattern.search(line) for pattern in checks.PRIVACY_RES))


if __name__ == "__main__":
    unittest.main()
