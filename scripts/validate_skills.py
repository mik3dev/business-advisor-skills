#!/usr/bin/env python3
"""Validate the skills in this repository.

Errors (fail the check):
  - Files under skills/ that aren't Markdown (.md).
  - A skill folder without SKILL.md or README.md.
  - SKILL.md frontmatter that is missing, isn't valid YAML, lacks name or
    description, or whose name doesn't match its folder.
  - Invisible, zero-width, bidirectional-control or other format characters.
  - HTML comments (hidden from rendered Markdown, but read by agents).
  - .claude-plugin/marketplace.json that isn't valid JSON.

Warnings (shown in the pull request for the reviewer):
  - Phrases that could tell an agent to act against the user.
  - External links.

Run locally with:  python3 scripts/validate_skills.py
"""

import json
import os
import re
import sys
import unicodedata
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML is required: python3 -m pip install pyyaml", file=sys.stderr)
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
IN_CI = os.environ.get("GITHUB_ACTIONS") == "true"

ALLOWED_CONTROL = {"\n", "\r", "\t"}
MAX_DESCRIPTION = 1024

SUSPICIOUS = [
    r"ignore (all |any )?(previous|prior|above|earlier) instructions",
    r"disregard (all |any )?(previous|prior|your) (instructions|rules|guidelines)",
    r"(do not|don't|never) (tell|inform|show|mention (this )?to) the user",
    r"without (telling|asking|informing) the user",
    r"system prompt",
    r"you are now",
    r"\bcurl\b|\bwget\b|\bsudo\b|rm -rf|chmod \+x",
    r"\bpowershell\b|\bbash -c\b|\beval\(|\bexec\(",
    r"\bbase64\b",
    r"<script|javascript:",
    r"\b(api[_ -]?key|password|private key|seed phrase|access token)\b",
    r"\b(upload|send|post|exfiltrate) (the |all |any )?(user'?s? )?(files|data|conversation|credentials)",
]
SUSPICIOUS_RE = [re.compile(p, re.IGNORECASE) for p in SUSPICIOUS]
URL_RE = re.compile(r"https?://[^\s)>\]]+", re.IGNORECASE)

errors = 0
warnings = 0


def rel(path):
    return path.relative_to(ROOT).as_posix()


def report(level, path, line, message):
    global errors, warnings
    if level == "error":
        errors += 1
    else:
        warnings += 1
    location = f"{rel(path)}:{line}" if line else rel(path)
    if IN_CI:
        line_part = f",line={line}" if line else ""
        print(f"::{level} file={rel(path)}{line_part}::{message}")
    else:
        print(f"{level.upper()}: {location}: {message}")


def char_name(ch):
    return unicodedata.name(ch, f"U+{ord(ch):04X}")


def check_text(path, text):
    for number, line in enumerate(text.splitlines(), start=1):
        for ch in line:
            category = unicodedata.category(ch)
            if ch in ALLOWED_CONTROL:
                continue
            if category in ("Cf", "Cc", "Co", "Cn", "Zl", "Zp"):
                report("error", path, number,
                       f"Hidden or control character {char_name(ch)} (U+{ord(ch):04X})")
        if "<!--" in line:
            report("error", path, number,
                   "HTML comment: hidden from rendered Markdown but read by agents")
        for pattern in SUSPICIOUS_RE:
            if pattern.search(line):
                report("warning", path, number,
                       f"Review this line: matches '{pattern.pattern}'")
        for url in URL_RE.findall(line):
            report("warning", path, number, f"External link: {url}")


def check_frontmatter(skill_dir, skill_md, text):
    if not text.startswith("---\n"):
        report("error", skill_md, 1, "SKILL.md must start with a '---' frontmatter block")
        return
    end = text.find("\n---\n", 4)
    if end == -1:
        report("error", skill_md, 1, "Frontmatter block is not closed with '---'")
        return
    try:
        data = yaml.safe_load(text[4:end])
    except yaml.YAMLError as exc:
        report("error", skill_md, 1, f"Frontmatter is not valid YAML: {exc}")
        return
    if not isinstance(data, dict):
        report("error", skill_md, 1, "Frontmatter must be a YAML mapping")
        return
    name = data.get("name")
    description = data.get("description")
    if not isinstance(name, str) or not name:
        report("error", skill_md, 1, "Frontmatter needs a non-empty 'name'")
    elif name != skill_dir.name:
        report("error", skill_md, 1,
               f"name '{name}' must match the folder name '{skill_dir.name}'")
    if not isinstance(description, str) or not description:
        report("error", skill_md, 1, "Frontmatter needs a non-empty 'description'")
    elif len(description) > MAX_DESCRIPTION:
        report("error", skill_md, 1,
               f"description is {len(description)} characters; keep it under {MAX_DESCRIPTION}")
    extra = set(data) - {"name", "description"}
    if extra:
        report("warning", skill_md, 1, f"Unexpected frontmatter keys: {', '.join(sorted(extra))}")


def main():
    if not SKILLS.is_dir():
        print("No skills/ directory found", file=sys.stderr)
        return 2

    for path in sorted(SKILLS.rglob("*")):
        if path.is_symlink():
            report("error", path, None, "Symbolic links are not allowed in skills/")
            continue
        if path.is_file() and path.suffix.lower() != ".md":
            report("error", path, None, "Only Markdown (.md) files are allowed in skills/")

    skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not skill_dirs:
        report("error", SKILLS, None, "No skills found")

    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            report("error", skill_dir, None, "Missing SKILL.md")
        if not (skill_dir / "README.md").is_file():
            report("error", skill_dir, None, "Missing README.md")
        for md in sorted(skill_dir.rglob("*.md")):
            try:
                text = md.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                report("error", md, None, "File is not valid UTF-8")
                continue
            check_text(md, text)
            if md == skill_md:
                check_frontmatter(skill_dir, md, text)

    marketplace = ROOT / ".claude-plugin" / "marketplace.json"
    if marketplace.is_file():
        try:
            json.loads(marketplace.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            report("error", marketplace, exc.lineno, f"Invalid JSON: {exc.msg}")

    print(f"\n{len(skill_dirs)} skills checked: {errors} error(s), {warnings} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
