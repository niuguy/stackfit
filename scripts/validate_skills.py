#!/usr/bin/env python3
"""Validate the small, portable subset of the Agent Skills format used here."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\((references/[^)#]+\.md)(?:#[^)]+)?\)")


def validate_skill(directory: Path) -> list[str]:
    errors: list[str] = []
    skill_file = directory / "SKILL.md"
    if not skill_file.is_file():
        return [f"{directory.relative_to(ROOT)}: missing SKILL.md"]

    text = skill_file.read_text(encoding="utf-8")
    if "TODO" in text:
        errors.append(f"{skill_file.relative_to(ROOT)}: contains TODO")

    match = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        errors.append(f"{skill_file.relative_to(ROOT)}: invalid YAML frontmatter")
        return errors

    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            errors.append(f"{skill_file.relative_to(ROOT)}: invalid frontmatter line {line!r}")
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()

    if set(fields) != {"name", "description"}:
        errors.append(
            f"{skill_file.relative_to(ROOT)}: frontmatter must contain only name and description"
        )

    name = fields.get("name", "")
    if not NAME_RE.fullmatch(name):
        errors.append(f"{skill_file.relative_to(ROOT)}: invalid skill name {name!r}")
    if name != directory.name:
        errors.append(f"{skill_file.relative_to(ROOT)}: name must match directory")
    if not fields.get("description"):
        errors.append(f"{skill_file.relative_to(ROOT)}: description is empty")

    for relative in LINK_RE.findall(text):
        if not (directory / relative).is_file():
            errors.append(f"{skill_file.relative_to(ROOT)}: missing linked file {relative}")

    openai_yaml = directory / "agents" / "openai.yaml"
    if openai_yaml.is_file():
        metadata = openai_yaml.read_text(encoding="utf-8")
        if f"${name}" not in metadata:
            errors.append(
                f"{openai_yaml.relative_to(ROOT)}: default prompt must mention ${name}"
            )

    return errors


def main() -> int:
    if not SKILLS.is_dir():
        print("skills/: directory not found", file=sys.stderr)
        return 1

    directories = sorted(path for path in SKILLS.iterdir() if path.is_dir())
    if not directories:
        print("skills/: no skills found", file=sys.stderr)
        return 1

    errors = [error for directory in directories for error in validate_skill(directory)]
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print(f"Validated {len(directories)} skill(s): {', '.join(d.name for d in directories)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
