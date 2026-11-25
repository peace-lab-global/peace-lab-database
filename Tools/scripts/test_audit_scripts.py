#!/usr/bin/env python3
"""Regression tests for six-book audit inventory and score verification."""
from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load(name: str):
    path = ROOT / "Tools" / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


inventory = load("audit_six_books")
verifier = load("verify_book_audits")


class ScoreTests(unittest.TestCase):
    def test_grade_boundaries(self) -> None:
        cases = [(100, "A"), (90, "A"), (89, "B"), (80, "B"), (79, "C"),
                 (70, "C"), (69, "D"), (60, "D"), (59, "F"), (0, "F")]
        for score, expected in cases:
            with self.subTest(score=score):
                self.assertEqual(verifier.grade(score), expected)

    def test_maximum_total(self) -> None:
        self.assertEqual(sum(verifier.WEIGHTS.values()), 20)
        self.assertEqual(sum(5 * weight for weight in verifier.WEIGHTS.values()), 100)
        self.assertEqual(set(verifier.WEIGHTS), set(verifier.DIMENSIONS))
        self.assertEqual(set(verifier.GATES), {"safety", "evidence", "task_contract", "text_equivalent", "optionality"})


class InventoryTests(unittest.TestCase):
    def test_consistent_and_inconsistent_tables(self) -> None:
        valid = ["| A | B |", "|---|---|", "| 1 | 2 |", "", "text"]
        invalid = ["| A | B |", "|---|---|", "| 1 | 2 | 3 |"]
        self.assertEqual(inventory.table_issues(valid), (1, 0))
        self.assertEqual(inventory.table_issues(invalid), (1, 1))

    def test_heading_slug(self) -> None:
        self.assertEqual(inventory.github_slug("12.1 思维模式：失败是数据的前提"), "121-思维模式失败是数据的前提")
        self.assertEqual(inventory.github_slug("**Hello** `World`"), "hello-world")

    def test_explicit_duplicate_and_fenced_headings(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.md"
            path.write_text(
                '<a id="s01"></a>\n## Repeat\n## Repeat\n```\n## Not a heading\n```\n',
                encoding="utf-8",
            )
            anchors = inventory.anchor_set(path)
            self.assertIn("s01", anchors)
            self.assertIn("repeat", anchors)
            self.assertIn("repeat-1", anchors)
            self.assertNotIn("not-a-heading", anchors)

    def test_local_target_classification(self) -> None:
        self.assertIsNone(inventory.local_target("https://example.com"))
        self.assertIsNone(inventory.local_target("#section"))
        self.assertEqual(inventory.local_target("../INDEX.md#anchor"), "../INDEX.md#anchor")


if __name__ == "__main__":
    unittest.main(verbosity=2)
