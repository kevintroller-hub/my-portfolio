#!/usr/bin/env python3
"""Validate skills against CONTRIBUTING.md rules."""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Install PyYAML: pip3 install pyyaml")
    sys.exit(1)

CATEGORIES = {"plan", "create", "review", "build-deliver", "iterate-improve", "general"}


def validate_skill(skill_dir: Path, category: str | None) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"{skill_dir}: missing SKILL.md"]

    text = skill_md.read_text()
    match = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    if not match:
        return [f"{skill_dir}: SKILL.md needs YAML frontmatter"]

    try:
        fm = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        return [f"{skill_dir}: invalid YAML frontmatter: {exc}"]

    if not isinstance(fm, dict):
        return [f"{skill_dir}: frontmatter must be a mapping"]

    name = str(fm.get("name") or "").strip()
    description = str(fm.get("description") or "").strip()
    author = ""
    if isinstance(fm.get("author"), str):
        author = fm["author"].strip()
    metadata = fm.get("metadata") or {}
    if not author and isinstance(metadata, dict):
        author = str(metadata.get("author") or "").strip()

    if not name:
        errors.append(f"{skill_dir}: missing name")
    elif not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", name):
        errors.append(f"{skill_dir}: name '{name}' must be kebab-case")
    elif name != skill_dir.name:
        errors.append(f"{skill_dir}: folder '{skill_dir.name}' must match name '{name}'")

    if not description:
        errors.append(f"{skill_dir}: missing description")
    else:
        if len(description) < 10:
            errors.append(f"{skill_dir}: description is shorter than 10 characters")
        if len(description) > 200:
            errors.append(
                f"{skill_dir}: description is {len(description)} characters (max 200)"
            )
        if "<" in description or ">" in description:
            errors.append(f"{skill_dir}: description cannot contain angle brackets")

    if not author:
        errors.append(f"{skill_dir}: missing author (top-level or metadata.author)")

    body_lines = text[match.end() :].lstrip("\n").count("\n") + 1
    if body_lines > 500:
        errors.append(f"{skill_dir}: SKILL.md body is {body_lines} lines (keep under 500)")

    if category and category not in CATEGORIES:
        errors.append(f"{skill_dir}: category '{category}' is not one of {sorted(CATEGORIES)}")

    return errors


def find_skills(root: Path) -> list[tuple[Path, str | None]]:
    found = []
    for skill_md in root.rglob("SKILL.md"):
        skill_dir = skill_md.parent
        category = skill_dir.parent.name if skill_dir.parent != root else None
        found.append((skill_dir, category))
    return found


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    skills = find_skills(root)
    if not skills:
        print(f"No SKILL.md files under {root}")
        return 1

    all_errors: list[str] = []
    for skill_dir, category in sorted(skills):
        errs = validate_skill(skill_dir, category)
        rel = skill_dir.relative_to(root)
        if errs:
            print(f"FAIL  {rel}")
            for err in errs:
                print(f"      {err}")
            all_errors.extend(errs)
        else:
            print(f"PASS  {rel}")

    print()
    if all_errors:
        print(f"{len(all_errors)} error(s)")
        return 1
    print(f"{len(skills)} skill(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
