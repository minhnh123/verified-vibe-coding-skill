#!/usr/bin/env python3
"""Stdlib-only static validator for the verified-vibe-coding skill.

Runs 6 structural and cross-file invariant checks with zero third-party
dependencies so it executes identically on Windows, macOS, Linux, and CI.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / ".agents" / "skills" / "verified-vibe-coding"
SKILL_MD = SKILL_DIR / "SKILL.md"
REFS_DIR = SKILL_DIR / "references"
TEMPLATES_DIR = SKILL_DIR / "templates"
EVALS_DIR = ROOT / "evals"
SCENARIOS_DIR = EVALS_DIR / "scenarios"

MAX_DESC_WORDS = 65
MAX_SKILL_LINES = 135

REL_LINK_RE = re.compile(r"\]\(((?![a-zA-Z][a-zA-Z0-9+.-]*:|#|/)[^)#\s]+)(?:#[^)]*)?\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_frontmatter(lines: list[str]) -> tuple[dict[str, str], list[str]]:
    if not lines or lines[0].strip() != "---":
        return {}, ["SKILL.md is missing opening YAML frontmatter delimiter '---'."]
    end_idx = -1
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx == -1:
        return {}, ["SKILL.md is missing closing YAML frontmatter delimiter '---'."]

    fm_lines = lines[1:end_idx]
    data: dict[str, str] = {}
    i = 0
    while i < len(fm_lines):
        raw = fm_lines[i]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if ":" not in raw:
            return {}, [f"Invalid frontmatter line {i + 2}: {raw!r}"]
        key, val = raw.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val in {">-", ">", "|-", "|"}:
            folded: list[str] = []
            i += 1
            while i < len(fm_lines) and (
                fm_lines[i].startswith((" ", "\t")) or not fm_lines[i].strip()
            ):
                if fm_lines[i].strip():
                    folded.append(fm_lines[i].strip())
                i += 1
            data[key] = " ".join(folded)
            continue
        data[key] = val
        i += 1
    return data, []


def check_frontmatter_and_budget() -> list[str]:
    errors: list[str] = []
    if not SKILL_MD.is_file():
        return [f"Missing entrypoint: {SKILL_MD}"]
    lines = read_text(SKILL_MD).splitlines()
    fm, fm_errors = parse_frontmatter(lines)
    errors.extend(fm_errors)
    if fm.get("name") != "verified-vibe-coding":
        errors.append(
            f"Expected frontmatter name 'verified-vibe-coding', got {fm.get('name')!r}."
        )
    desc = fm.get("description", "").strip()
    if not desc:
        errors.append("Frontmatter 'description' must be non-empty.")
    else:
        word_count = len(desc.split())
        if word_count > MAX_DESC_WORDS:
            errors.append(
                f"Frontmatter description has {word_count} words (max {MAX_DESC_WORDS} for trigger-only discipline)."
            )
    if len(lines) > MAX_SKILL_LINES:
        errors.append(
            f"SKILL.md has {len(lines)} lines (max {MAX_SKILL_LINES} to preserve Progressive Disclosure)."
        )
    return errors


def check_progressive_disclosure_completeness() -> list[str]:
    errors: list[str] = []
    skill_text = read_text(SKILL_MD)
    linked_targets: set[Path] = set()
    for match in REL_LINK_RE.finditer(skill_text):
        rel = match.group(1)
        resolved = (SKILL_MD.parent / rel).resolve()
        linked_targets.add(resolved)
        if not resolved.exists():
            errors.append(f"SKILL.md links to missing file: {rel}")

    for folder in (REFS_DIR, TEMPLATES_DIR):
        if not folder.is_dir():
            errors.append(f"Missing expected directory: {folder}")
            continue
        for md_file in sorted(folder.glob("*.md")):
            if md_file.resolve() not in linked_targets:
                rel_path = md_file.relative_to(ROOT).as_posix()
                errors.append(
                    f"Orphaned skill file not referenced in SKILL.md: {rel_path}"
                )
    return errors


def check_relative_links() -> list[str]:
    errors: list[str] = []
    scan_files: list[Path] = [ROOT / "README.md", SKILL_MD]
    scan_files.extend(sorted(REFS_DIR.glob("*.md")))
    scan_files.extend(sorted(TEMPLATES_DIR.glob("*.md")))
    if (EVALS_DIR / "README.md").is_file():
        scan_files.append(EVALS_DIR / "README.md")
    if SCENARIOS_DIR.is_dir():
        scan_files.extend(sorted(SCENARIOS_DIR.glob("*.md")))

    for md_file in scan_files:
        text = read_text(md_file)
        in_fence = False
        fence_char = ""
        fence_len = 0
        for line_no, line in enumerate(text.splitlines(), start=1):
            fence_match = FENCE_RE.match(line)
            if fence_match:
                token = fence_match.group(1)
                if not in_fence:
                    in_fence = True
                    fence_char = token[0]
                    fence_len = len(token)
                elif token[0] == fence_char and len(token) >= fence_len:
                    in_fence = False
                continue
            if in_fence:
                continue
            for match in REL_LINK_RE.finditer(line):
                rel = match.group(1)
                target = (md_file.parent / rel).resolve()
                if not target.exists():
                    src_rel = md_file.relative_to(ROOT).as_posix()
                    errors.append(f"Broken link in {src_rel}:{line_no} -> {rel}")
    return errors


def check_duplicate_headings() -> list[str]:
    errors: list[str] = []
    skill_md_files = [SKILL_MD]
    skill_md_files.extend(sorted(REFS_DIR.glob("*.md")))
    skill_md_files.extend(sorted(TEMPLATES_DIR.glob("*.md")))

    for md_file in skill_md_files:
        in_fence = False
        fence_char = ""
        fence_len = 0
        # Stack of (level, heading_title); map parent_path -> seen sibling titles
        stack: list[tuple[int, str]] = []
        seen_by_parent: dict[tuple[str, ...], dict[tuple[int, str], int]] = {}
        for line_no, line in enumerate(read_text(md_file).splitlines(), start=1):
            fence_match = FENCE_RE.match(line)
            if fence_match:
                token = fence_match.group(1)
                if not in_fence:
                    in_fence = True
                    fence_char = token[0]
                    fence_len = len(token)
                elif token[0] == fence_char and len(token) >= fence_len:
                    in_fence = False
                continue
            if in_fence:
                continue
            h_match = HEADING_RE.match(line)
            if not h_match:
                continue
            level = len(h_match.group(1))
            title = h_match.group(2).strip()
            while stack and stack[-1][0] >= level:
                stack.pop()
            parent_key = tuple(item[1] for item in stack)
            siblings = seen_by_parent.setdefault(parent_key, {})
            key = (level, title.lower())
            if key in siblings:
                src_rel = md_file.relative_to(ROOT).as_posix()
                errors.append(
                    f"Duplicate heading in {src_rel}:{line_no} (first at line {siblings[key]}): {title!r}"
                )
            else:
                siblings[key] = line_no
            stack.append((level, title))
    return errors


def check_cross_file_invariants() -> list[str]:
    errors: list[str] = []
    invariant_groups: list[tuple[str, list[Path], list[str]]] = [
        (
            "Rule 4 architectural deviation",
            [
                SKILL_MD,
                REFS_DIR / "autonomous-loop-protocol.md",
                TEMPLATES_DIR / "ACCEPTANCE.md",
                TEMPLATES_DIR / "impossible.md",
            ],
            ["Rule 4"],
        ),
        (
            "Vibe Security Baseline",
            [
                SKILL_MD,
                REFS_DIR / "autonomous-loop-protocol.md",
                REFS_DIR / "independent-verifier.md",
                TEMPLATES_DIR / "ACCEPTANCE.md",
            ],
            ["Vibe Security Baseline"],
        ),
        (
            "Disk-Backed Live Execution State",
            [
                REFS_DIR / "kickoff-interview.md",
                REFS_DIR / "autonomous-loop-protocol.md",
                TEMPLATES_DIR / "ACCEPTANCE.md",
            ],
            ["Live Execution State"],
        ),
        (
            "Independent Two-Stage Verifier",
            [
                SKILL_MD,
                REFS_DIR / "autonomous-loop-protocol.md",
                TEMPLATES_DIR / "ACCEPTANCE.md",
            ],
            ["Independent"],
        ),
        (
            "Default-Strict Beat 1 Gate",
            [
                SKILL_MD,
                REFS_DIR / "kickoff-interview.md",
                REFS_DIR / "autonomous-loop-protocol.md",
            ],
            ["auto-approve Beat 1"],
        ),
        (
            "Opt-in UI Preview Checkpoint",
            [
                SKILL_MD,
                REFS_DIR / "kickoff-interview.md",
                REFS_DIR / "autonomous-loop-protocol.md",
                REFS_DIR / "independent-verifier.md",
                TEMPLATES_DIR / "ACCEPTANCE.md",
            ],
            ["UI Preview Checkpoint"],
        ),
        (
            "Quick Preview Profile & PREVIEW_READY",
            [
                SKILL_MD,
                REFS_DIR / "kickoff-interview.md",
                REFS_DIR / "autonomous-loop-protocol.md",
                TEMPLATES_DIR / "ACCEPTANCE.md",
            ],
            ["Quick Preview", "PREVIEW_READY"],
        ),
        (
            "Mode C Fast Iterate",
            [
                SKILL_MD,
                REFS_DIR / "autonomous-loop-protocol.md",
            ],
            ["Fast Iterate"],
        ),
    ]

    for label, paths, markers in invariant_groups:
        for path in paths:
            if not path.is_file():
                errors.append(
                    f"[{label}] Missing file: {path.relative_to(ROOT).as_posix()}"
                )
                continue
            text = read_text(path)
            for marker in markers:
                if marker not in text:
                    rel_path = path.relative_to(ROOT).as_posix()
                    errors.append(
                        f"[{label}] Missing marker {marker!r} in {rel_path}"
                    )
    return errors


CAP_PATTERNS: dict[Path, list[str]] = {
    SKILL_MD: [r"\*\*5 rounds\*\*", r"\*\*15 total repair rounds\*\*"],
    REFS_DIR / "autonomous-loop-protocol.md": [r"hard cap: \*\*5\*\*", r"hard cap: \*\*15\*\*"],
    TEMPLATES_DIR / "ACCEPTANCE.md": [r"per Issue:\*\* `5`", r"per Session:\*\* `15`"],
    TEMPLATES_DIR / "impossible.md": [r"\b5 distinct-hypothesis repair rounds", r"reached \*\*15\*\*"],
}


def check_repair_caps() -> list[str]:
    errors: list[str] = []
    for path, patterns in CAP_PATTERNS.items():
        text = read_text(path) if path.is_file() else ""
        for pat in patterns:
            if not re.search(pat, text):
                errors.append(
                    f"[Dual repair caps (5/15)] Missing pattern {pat!r} in {path.relative_to(ROOT).as_posix()}"
                )
    return errors


def check_eval_scenarios() -> list[str]:
    errors: list[str] = []
    if not SCENARIOS_DIR.is_dir():
        return [f"Missing scenarios directory: {SCENARIOS_DIR.relative_to(ROOT).as_posix()}"]
    files = sorted(SCENARIOS_DIR.glob("[0-9][0-9]-*.md"))
    if len(files) < 6:
        errors.append(
            f"Expected at least 6 numbered eval scenarios in evals/scenarios/, found {len(files)}."
        )
    required_headings = [
        "## Objective",
        "## Sandbox Setup",
        "## Prompt",
        "## Pass Criteria",
        "## Fail Conditions",
    ]
    for path in files:
        text = read_text(path)
        for heading in required_headings:
            if not re.search(rf"(?m)^{re.escape(heading)}\s*$", text):
                rel_path = path.relative_to(ROOT).as_posix()
                errors.append(f"Scenario {rel_path} is missing heading: {heading}")
    return errors


def main() -> int:
    checks = [
        ("Frontmatter & Progressive Disclosure Budget", check_frontmatter_and_budget),
        ("Progressive Disclosure Completeness", check_progressive_disclosure_completeness),
        ("Relative Markdown Links", check_relative_links),
        ("Duplicate Headings Guard", check_duplicate_headings),
        ("Cross-File Invariant Synchronization", lambda: check_cross_file_invariants() + check_repair_caps()),
        ("Behavioral Eval Scenarios Schema", check_eval_scenarios),
    ]

    all_errors: list[str] = []
    for name, fn in checks:
        errs = fn()
        status = "PASS" if not errs else "FAIL"
        print(f"[{status}] {name}")
        for err in errs:
            print(f"       - {err}")
        all_errors.extend(errs)

    print()
    if all_errors:
        print(f"Validation FAILED ({len(all_errors)} issue(s)).")
        return 1
    print(f"Validation PASSED ({len(checks)}/{len(checks)} checks).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
