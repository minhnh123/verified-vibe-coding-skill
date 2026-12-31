"""Self-tests: the validator must fail when the skill is mutated (stdlib only)."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = Path(".agents/skills/verified-vibe-coding")


def run_on_copy(mutate=None) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "repo"
        shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", ".pytest_cache", "__pycache__"))
        if mutate:
            mutate(dst)
        return subprocess.run([sys.executable, str(dst / "evals" / "validate_skill.py")], capture_output=True).returncode


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, old
    path.write_text(text.replace(old, new), encoding="utf-8")


class ValidatorTests(unittest.TestCase):
    def test_clean_repo_passes(self):
        self.assertEqual(run_on_copy(), 0)

    def test_changed_repair_cap_fails(self):
        self.assertEqual(run_on_copy(lambda d: edit(d / SKILL / "templates/ACCEPTANCE.md", "per Issue:** `5`", "per Issue:** `9`")), 1)

    def test_link_without_dot_slash_fails(self):
        def m(d):
            p = d / SKILL / "SKILL.md"
            p.write_text(p.read_text(encoding="utf-8") + "\nSee [x](references/missing.md).\n", encoding="utf-8")
        self.assertEqual(run_on_copy(m), 1)


if __name__ == "__main__":
    unittest.main()
