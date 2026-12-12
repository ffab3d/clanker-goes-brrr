"""Run from the checkout with python3 -B -m unittest discover -s skills/brrr-discover/scripts."""

import doctest
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import field


ROOT = Path(__file__).resolve().parents[1]
HEADER = "task,arm,kind,nudge,kept,removed,noise,minutes\n"
RATIO = "baseline_over_discovery_nudge_rate"


def score(*lines):
    return field.summarize(field.read_rows(io.StringIO(HEADER + "\n".join(lines))))


class Examples(unittest.TestCase):
    def test_every_example_has_a_link_and_runs(self):
        index = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\((references/[^)]+\.md)\)", index)
        files = sorted((ROOT / "references").glob("*.md"))
        self.assertTrue(files)
        self.assertCountEqual([ROOT / link for link in links], files)
        for path in files:
            with self.subTest(path=path.name):
                result = doctest.testfile(str(path), module_relative=False, encoding="utf-8",
                                          verbose=False)
                self.assertGreater(result.attempted, 0)
                self.assertEqual(result.failed, 0)


class FieldCheck(unittest.TestCase):
    def test_intervention_is_visible_before_followup(self):
        result = score("a,baseline,open,1,,,,7", "b,baseline,open,0,1,1,,",
                       "c,baseline,open,0,1,0,,3", "d,baseline,quiet,,,,1,0")
        group = result["arms"]["baseline"]
        self.assertEqual(group["assigned"], 4)
        self.assertEqual(group["owner_nudge"], dict(yes=1, observed=3, pending=0))
        self.assertEqual(group["unprompted_retained_gain"], dict(yes=1, observed=3, pending=0))
        self.assertEqual(group["quiet_noise"], dict(yes=1, observed=1, pending=0))
        self.assertEqual(group["median_minutes"], 3)
        self.assertEqual(group["reviews_timed"], 3)

    def test_decisive_failures_cannot_disappear_into_pending(self):
        group = score("a,discovery,open,0,1,1,,5",
                      "b,discovery,open,,0,0,,8",
                      "c,discovery,open,1,,,,",
                      "d,discovery,open,0,,0,,",
                      "e,discovery,open,0,1,,,")["arms"]["discovery"]
        self.assertEqual(group["unprompted_retained_gain"], dict(yes=1, observed=4, pending=1))
        self.assertEqual(group["owner_nudge"], dict(yes=1, observed=4, pending=1))

    def test_quiet_and_pending_are_separate(self):
        group = score("a,discovery,open,,,,,", "b,discovery,quiet,,,,,")["arms"]["discovery"]
        self.assertEqual(group["owner_nudge"], dict(yes=0, observed=0, pending=1))
        self.assertEqual(group["quiet_noise"], dict(yes=0, observed=0, pending=1))
        self.assertIsNone(group["median_minutes"])

    def test_ratio_uses_rates_and_withholds_incomplete_comparisons(self):
        baseline = ["a,baseline,open,1,1,1,,", "b,baseline,open,0,1,1,,"]
        pilot = [f"p{i},discovery,open,{int(i == 0)},1,1,," for i in range(20)]
        result = score(*baseline, *pilot)
        self.assertEqual(result[RATIO], 10)
        self.assertEqual(result["arms"]["discovery"]["unprompted_retained_gain"]["yes"], 19)
        self.assertIsNone(score(*baseline, *pilot, "z,discovery,open,,,,,")[RATIO])
        self.assertIsNone(score(*baseline, *pilot[1:])[RATIO])
        self.assertIsNone(score(*pilot)[RATIO])
        self.assertIsNone(score()[RATIO])

    def test_reject_ambiguous_data(self):
        bad = ["a,discovery,quiet,,,,0,1", "x,missing,open,,,,,", "x,baseline,open,2,,,,",
               "x,baseline,open", "x,baseline,open,,,,,,", "x,baseline,quiet,0,,,,",
               "x,discovery,open,,,,0,", "x,baseline,quiet,,,,0,-1",
               "x,baseline,quiet,,,,0,nan", "x,discovery,quiet,,,,0,inf"]
        for row in bad:
            with self.subTest(row=row), self.assertRaises(ValueError):
                score("a,baseline,open,1,,,,", row)

    def test_cli_and_documented_example(self):
        cmd = [sys.executable, "-B", str(ROOT / "scripts" / "field.py")]
        template = subprocess.check_output(cmd + ["--template"], text=True)
        self.assertEqual(template, HEADER)
        doc = (ROOT.parents[1] / "docs" / "discovery-field-check.md").read_text(encoding="utf-8")
        sample = doc.split("```csv\n", 1)[1].split("```", 1)[0]
        self.assertTrue(sample.startswith(template))
        with tempfile.TemporaryDirectory() as directory:
            log = Path(directory) / "decisions.csv"
            log.write_text(sample, encoding="utf-8-sig")
            result = json.loads(subprocess.check_output(cmd + [str(log), "--json"]))
            self.assertIsNone(result[RATIO])
            self.assertEqual(result["arms"]["discovery"]["median_minutes"], 3)
            text = subprocess.check_output(cmd + [str(log)], text=True)
            self.assertIn("owner nudge  1/2", text)
            self.assertIn("1 pending", text)
            self.assertEqual(log.read_text(encoding="utf-8-sig"), sample)
