"""Automated verification tests for statistics-probability-course."""

from __future__ import annotations

import ast
import importlib.util
import random
import re
import subprocess
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "demos"))
sys.path.insert(0, str(REPO_ROOT / "exercises"))
sys.path.insert(0, str(REPO_ROOT / "course" / "solutions"))

import demo_01_distribution_plotter as d1  # noqa: E402
import demo_02_mean_variance_spread as d2  # noqa: E402
import demo_03_bayes_calculator as d3  # noqa: E402
import demo_04_sampling_bias as d4  # noqa: E402
import demo_05_signal_vs_noise as d5  # noqa: E402
import exercise_01_distributions as ex1  # noqa: E402
import exercise_02_spread_and_bayes as ex2  # noqa: E402
import exercise_03_sampling_and_signal as ex3  # noqa: E402
import solution_01_distributions as sol1  # noqa: E402
import solution_02_spread_and_bayes as sol2  # noqa: E402
import solution_03_sampling_and_signal as sol3  # noqa: E402


class _SVGStructureParser(HTMLParser):
    """Pure-Python SVG tag/attribute inspector (avoids C-extension libexpat issues)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root_attrs: dict[str, str | None] = {}
        self.seen_svg_open = False
        self.seen_svg_close = False
        self.shapes: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._record_tag(tag, attrs)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._record_tag(tag, attrs)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "svg":
            self.seen_svg_close = True

    def _record_tag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        name = tag.lower()
        if name == "svg" and not self.seen_svg_open:
            self.seen_svg_open = True
            self.root_attrs = dict(attrs)
        elif name in {"rect", "circle", "line", "path", "polygon"}:
            self.shapes.append(name)


def _assert_valid_svg(testcase: unittest.TestCase, svg_path: Path) -> None:
    """Validate an SVG document's envelope, dimensions, and non-empty vector primitives."""
    testcase.assertTrue(svg_path.exists(), f"Missing SVG file: {svg_path}")
    text = svg_path.read_text(encoding="utf-8")
    parser = _SVGStructureParser()
    parser.feed(text)
    parser.close()
    testcase.assertTrue(parser.seen_svg_open, f"Missing <svg> opening tag in {svg_path}")
    testcase.assertTrue(parser.seen_svg_close, f"Missing </svg> closing tag in {svg_path}")
    has_size = ("width" in parser.root_attrs and "height" in parser.root_attrs) or "viewbox" in parser.root_attrs
    testcase.assertTrue(has_size, f"Missing SVG dimensions/viewBox in {svg_path}")
    testcase.assertGreater(len(parser.shapes), 3, f"SVG appears empty in {svg_path}")
    testcase.assertRegex(text, re.compile(r"<svg\b[^>]*xmlns=", re.IGNORECASE), f"Missing SVG xmlns in {svg_path}")


def _assert_starter_or_solved(testcase: unittest.TestCase, mod: object, rel_path: str, expected_funcs: list[str]) -> None:
    """Verify student exercise parses cleanly, exports required APIs, and runs or raises TODO."""
    src_path = REPO_ROOT / rel_path
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for fn in expected_funcs:
        testcase.assertIn(fn, defined, f"{rel_path} missing function {fn}")
    try:
        mod.run_self_check()  # type: ignore[attr-defined]
    except NotImplementedError as exc:
        testcase.assertIn("TODO", str(exc), f"{rel_path} should raise a clear TODO NotImplementedError before completion")


class TestDemonstrations(unittest.TestCase):
    def test_demo_01_distributions_and_svg(self) -> None:
        datasets = d1.generate_datasets(seed=42, n=1000)
        self.assertEqual(len(datasets), 3)
        norm = d1.summarize(datasets["Normal (API Latency, ms)"])
        skew = d1.summarize(datasets["Right-Skewed (Order Value, $)"])
        heavy = d1.summarize(datasets["Heavy-Tailed (Error Spike Size)"])
        self.assertLess(abs(norm["mean"] - norm["median"]), 5.0)
        self.assertGreater(skew["mean"], skew["median"])
        self.assertGreater(heavy["max"], heavy["median"] * 10)

        out = d1.write_svg_comparison(datasets, d1.SVG_PATH)
        _assert_valid_svg(self, out)

    def test_demo_02_same_mean_different_spread_and_svg(self) -> None:
        a = [18.0, 19.0, 20.0, 20.0, 20.0, 21.0, 22.0]
        b = [2.0, 5.0, 10.0, 20.0, 30.0, 35.0, 38.0]
        ma = d2.compute_spread_metrics(a)
        mb = d2.compute_spread_metrics(b)
        self.assertAlmostEqual(ma["mean"], 20.0)
        self.assertAlmostEqual(mb["mean"], 20.0)
        self.assertAlmostEqual(ma["median"], 20.0)
        self.assertAlmostEqual(mb["median"], 20.0)
        self.assertGreater(mb["variance"], ma["variance"] * 50)

        out = d2.write_spread_svg(a, b, d2.SVG_PATH)
        _assert_valid_svg(self, out)

    def test_demo_03_bayes_presets_and_fractional_priors(self) -> None:
        for name, scenario in d3.SCENARIOS.items():
            res = d3.compute_bayes(scenario)
            natural_posterior = res["tp_count"] / res["total_alerts"]
            self.assertAlmostEqual(natural_posterior, res["posterior"], places=12, msg=f"Mismatch in preset {name}")

        med = d3.compute_bayes(d3.SCENARIOS["pdf"])
        self.assertAlmostEqual(med["posterior"], 0.19, places=3)

        fraud = d3.compute_bayes(d3.SCENARIOS["fraud"])
        self.assertLess(fraud["posterior"], 0.10)
        self.assertGreater(fraud["fp_count"], fraud["tp_count"] * 5)

        fractional = d3.BayesScenario(
            name="Fractional Rare Screening",
            event_label="Event",
            signal_label="Positive",
            prior=0.00125,
            sensitivity=0.95,
            false_positive_rate=0.05,
        )
        f_res = d3.compute_bayes(fractional)
        self.assertEqual(int(f_res["population"]), 100_000)
        self.assertAlmostEqual(f_res["actual_positives"], 125.0, places=9)
        self.assertAlmostEqual(f_res["tp_count"] / f_res["total_alerts"], f_res["posterior"], places=12)

        non_terminating = d3.BayesScenario(
            name="Arbitrary Prior",
            event_label="Event",
            signal_label="Positive",
            prior=0.001234,
            sensitivity=0.92,
            false_positive_rate=0.03,
        )
        nt_res = d3.compute_bayes(non_terminating)
        self.assertAlmostEqual(nt_res["tp_count"] / nt_res["total_alerts"], nt_res["posterior"], places=12)

    def test_demo_04_sampling_bias_front_row_vs_random_and_svg(self) -> None:
        students = d4.build_classroom(seed=42)
        self.assertEqual(len(students), 120)
        front_row = [s for s in students if s.row == 1]
        pop_mean = sum(s.score for s in students) / len(students)
        front_mean = sum(s.score for s in front_row) / len(front_row)
        self.assertGreater(front_mean, pop_mean + 10.0)

        d4.run_classroom_scenario(seed=42, write_svg=True)
        _assert_valid_svg(self, d4.SVG_PATH)

    def test_demo_05_ab_signal_vs_noise(self) -> None:
        rng = random.Random(7)
        a_eq, b_eq = d5.simulate_ab_test(0.10, 0.10, 1000, rng)
        self.assertLess(abs(b_eq - a_eq), 0.05)
        a_sig, b_sig = d5.simulate_ab_test(0.10, 0.16, 1000, rng)
        self.assertGreater(b_sig, a_sig + 0.02)


class TestStudentExercisesAndInfrastructure(unittest.TestCase):
    def test_instructor_reference_solutions_pass(self) -> None:
        sol1.run_self_check()
        sol2.run_self_check()
        sol3.run_self_check()

    def test_student_exercises_starter_or_completed(self) -> None:
        _assert_starter_or_solved(
            self,
            ex1,
            "exercises/exercise_01_distributions.py",
            ["classify_distribution_shape", "recommend_ml_handling", "run_self_check"],
        )
        _assert_starter_or_solved(
            self,
            ex2,
            "exercises/exercise_02_spread_and_bayes.py",
            ["compare_spread", "bayes_posterior_out_of_10k", "run_self_check"],
        )
        _assert_starter_or_solved(
            self,
            ex3,
            "exercises/exercise_03_sampling_and_signal.py",
            ["check_sampling_representativeness", "evaluate_ab_observations", "run_self_check"],
        )

    def test_student_exercises_still_contain_todo_starters(self) -> None:
        for rel in (
            "exercises/exercise_01_distributions.py",
            "exercises/exercise_02_spread_and_bayes.py",
            "exercises/exercise_03_sampling_and_signal.py",
        ):
            text = (REPO_ROOT / rel).read_text(encoding="utf-8")
            self.assertIn("# TODO:", text, f"{rel} should remain a starter TODO exercise in repo baseline")
            self.assertIn("NotImplementedError", text, f"{rel} should raise NotImplementedError until implemented")

    def test_all_cli_demos_exit_zero(self) -> None:
        commands = [
            [sys.executable, "demos/demo_01_distribution_plotter.py", "--brief"],
            [sys.executable, "demos/demo_02_mean_variance_spread.py"],
            [sys.executable, "demos/demo_03_bayes_calculator.py", "--scenario", "medical"],
            [sys.executable, "demos/demo_03_bayes_calculator.py", "--scenario", "fraud"],
            [sys.executable, "demos/demo_03_bayes_calculator.py", "--prior", "0.00125", "--sensitivity", "0.95", "--fpr", "0.05"],
            [sys.executable, "demos/demo_04_sampling_bias.py"],
            [sys.executable, "demos/demo_05_signal_vs_noise.py"],
        ]
        for cmd in commands:
            res = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True, check=False)
            self.assertEqual(res.returncode, 0, f"{cmd} failed: {res.stderr}")

    def test_required_course_files_and_student_isolation(self) -> None:
        required = [
            "README.md",
            "AGENTS.md",
            "CLAUDE.md",
            "instructor-steps.md",
            "docs/course-toc.md",
            "docs/instructor-guide.md",
            "docs/student-guide.md",
            "course/modules/00-session-intro.md",
            "course/modules/01-distributions-and-shapes.md",
            "course/modules/02-mean-variance-and-spread.md",
            "course/modules/03-probability-conditional-bayes.md",
            "course/modules/04-sampling-bias-and-confidence.md",
            "course/modules/05-hypothesis-signal-vs-noise.md",
            "course/modules/06-session-conclusion.md",
            "course/slides/statistics-probability-slides.md",
            "course/solutions/README.md",
            "course/solutions/solution_01_distributions.py",
            "course/solutions/solution_02_spread_and_bayes.py",
            "course/solutions/solution_03_sampling_and_signal.py",
            "students/learning-guide.md",
            "students/scenarios-and-cheat-sheet.md",
            "students/self-check-quiz.md",
            "students/practice-bank.md",
            ".class/progress.template.md",
            ".practice/progress.template.md",
            ".claude/skills/setup-statistics-class/SKILL.md",
            ".claude/skills/teach-statistics-class/SKILL.md",
            ".claude/skills/setup-candidate/SKILL.md",
            ".claude/skills/practice-statistics/SKILL.md",
        ]
        for rel in required:
            self.assertTrue((REPO_ROOT / rel).exists(), f"Missing required course file: {rel}")

        student_files = [
            REPO_ROOT / "docs/student-guide.md",
            REPO_ROOT / "students/learning-guide.md",
            REPO_ROOT / "students/scenarios-and-cheat-sheet.md",
            REPO_ROOT / "students/self-check-quiz.md",
            REPO_ROOT / "students/practice-bank.md",
            REPO_ROOT / "exercises/README.md",
            REPO_ROOT / "exercises/exercise_01_distributions.py",
            REPO_ROOT / "exercises/exercise_02_spread_and_bayes.py",
            REPO_ROOT / "exercises/exercise_03_sampling_and_signal.py",
        ]
        forbidden_markers = [
            "Expected answers",
            "[Instructor Only",
            "course/solutions",
            "solution_01_distributions",
            "solution_02_spread_and_bayes",
            "solution_03_sampling_and_signal",
        ]
        for path in student_files:
            text = path.read_text(encoding="utf-8")
            for marker in forbidden_markers:
                self.assertNotIn(marker, text, f"Instructor/solution leak ({marker!r}) in {path}")


if __name__ == "__main__":
    unittest.main()
