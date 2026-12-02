"""Load a SKILL.md style file."""
from __future__ import annotations
import re

class Skill:
    def __init__(self, name: str, description: str, steps: list[str]) -> None:
        self.name = name
        self.description = description
        self.steps = steps
    @classmethod
    def parse(cls, text: str) -> "Skill":
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        if not lines or not lines[0].startswith("# "):
            raise ValueError("title required")
        name = lines[0][2:].strip()
        description = ""
        steps = []
        for line in lines[1:]:
            if line.lower().startswith("description:"):
                description = line.split(":", 1)[1].strip()
            elif re.match(r"\d+\.\s+", line):
                steps.append(re.sub(r"^\d+\.\s+", "", line))
        if not name or not description or not steps:
            raise ValueError("name, description, and one step required")
        return cls(name, description, steps)

def main() -> None:
    skill = Skill.parse("# Review\nDescription: Review a diff.\n1. Read the diff\n")
    print(skill.name, len(skill.steps))

if __name__ == "__main__":
    main()
