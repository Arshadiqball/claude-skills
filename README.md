# Claude Skills

Example Claude skills you can load. A skill file needs a name, a description, and at least one step.

People look this up as `claude skills github` when they want source code they can run, read, and change.

## Features

- Parses a simple skill markdown file.
- Name and description are required.
- Steps are the numbered lines.
- A skill with no steps is rejected.

## Quick start

```bash
python claude_skills.py
python test_claude_skills.py
```

## Example

```python
from claude_skills import Skill
print(Skill.parse("# Review\nDescription: Review a diff.\n1. Read the diff\n").name)
```

## How it fits together

Keep each skill as a markdown file. Skill.load() returns the structure an agent runner would read.

## Limits

The format is a small markdown subset: a title, a Description line, and numbered steps.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
