"""Integration tests for all 4 demos, scripts/smoke.py, and break/fix scripts."""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parent.parent


class TestDemosAndScripts(unittest.TestCase):
    def _run(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, *args],
            cwd=COURSE_ROOT,
            capture_output=True,
            text=True,
        )

    def test_demo1_and_bad_shape_variation(self) -> None:
        r1 = self._run("demos/demo1_timing_race.py", "--size", "50000")
        self.assertEqual(r1.returncode, 0, r1.stderr)
        self.assertIn("Speedup", r1.stdout)

        r2 = self._run("demos/demo1_timing_race.py", "--size", "50000", "--bad-shape")
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertIn("Caught expected ValueError", r2.stdout)

    def test_demo2_and_show_bug_variation(self) -> None:
        r1 = self._run("demos/demo2_dirty_csv_cleaning.py")
        self.assertEqual(r1.returncode, 0, r1.stderr)
        self.assertIn("Final clean rows     : 17", r1.stdout)

        r2 = self._run("demos/demo2_dirty_csv_cleaning.py", "--show-bug")
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertIn("STRING CONCATENATION", r2.stdout)

    def test_demo3_and_strict_variation(self) -> None:
        r1 = self._run("demos/demo3_broken_join.py")
        self.assertEqual(r1.returncode, 0, r1.stderr)
        self.assertIn("NAIVE MERGE (BUGGY)", r1.stdout)
        self.assertIn("FIXED MERGE", r1.stdout)

        r2 = self._run("demos/demo3_broken_join.py", "--strict")
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertIn("Caught MergeError", r2.stdout)

    def test_demo4_and_drop_all_variation(self) -> None:
        r1 = self._run("demos/demo4_groupby_pivot.py")
        self.assertEqual(r1.returncode, 0, r1.stderr)
        self.assertIn("Pivot Table", r1.stdout)

        r2 = self._run("demos/demo4_groupby_pivot.py", "--policy", "drop-all")
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertIn("lost valid sales", r2.stdout)

    def test_break_and_fix_cycle(self) -> None:
        try:
            brk = self._run("scripts/break_data.py", "duplicate-keys")
            self.assertEqual(brk.returncode, 0, brk.stderr)
            self.assertIn("fault injected: duplicate-keys", brk.stdout)
        finally:
            fix = self._run("scripts/fix_data.py")
            self.assertEqual(fix.returncode, 0, fix.stderr)
            self.assertIn("Restored", fix.stdout)

    def test_smoke_script(self) -> None:
        res = self._run("scripts/smoke.py")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIn("ALL CHECKS PASSED", res.stdout)


if __name__ == "__main__":
    unittest.main()
