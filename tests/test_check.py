import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import check


class Check(unittest.TestCase):
    def test_small_typing_differences_pass(self):
        self.assertTrue(check.is_right("  203.0.113[.]77 ", ["203.0.113.77"]))
        self.assertTrue(check.is_right("RSS feeds.", ["RSS Feeds"]))
        self.assertTrue(check.is_right("7,340,032", ["7340032"]))
        self.assertFalse(check.is_right("", ["203.0.113.77"]))

    def test_every_case_is_complete(self):
        cases = sorted((ROOT / "cases").glob("*/answers.json"))
        self.assertTrue(cases)
        for path in cases:
            case = json.loads(path.read_text(encoding="utf-8"))
            for name in ("README.md", "walkthrough.md", "data"):
                self.assertTrue((path.parent / name).exists(), f"{path.parent.name} needs {name}")
            for q in case["questions"]:
                self.assertTrue(q["accept"] and q["ask"] and q["hint"] and q["why"])

    def test_wrong_answers_then_reveal(self):
        q = {"ask": "a", "accept": ["yes"], "hint": "h", "why": "w"}
        self.assertFalse(check.ask(q, 1, 1, read=lambda _: "no"))
        replies = iter(["no", "yes"])
        self.assertTrue(check.ask(q, 1, 1, read=lambda _: next(replies)))


if __name__ == "__main__":
    unittest.main()
