# Business Advisor Skills

A collection of Claude skills that act as business advisors. Each skill turns a proven business method into a practical, step-by-step advisor you can use on your own projects.

The skills describe each method in their own words; they don't reproduce the text of any book.

## Skills

| Skill | Based on | What it helps with |
|---|---|---|
| [lean-startup-advisor](skills/lean-startup-advisor/) | Lean Startup, Lean Canvas, customer interviews, unit economics | Validating ideas, designing experiments and MVPs, metrics, pivot-or-persevere decisions |

## Installation

Each skill is a self-contained folder under `skills/`.

- **Claude app:** zip a skill folder (for example `skills/lean-startup-advisor/`) and upload it as a skill, if your plan or organization allows it.
- **Claude Code:** copy the skill folder into your skills directory (for example `~/.claude/skills/` for personal skills, or `.claude/skills/` inside a project).

## Repository layout

```
business-advisor-skills/
├── README.md
└── skills/
    └── <skill-name>/
        ├── SKILL.md        # Required: frontmatter (name, description) + core instructions
        ├── README.md       # Human-facing description of the skill
        ├── references/     # Optional: detailed guidance loaded on demand
        └── assets/         # Optional: templates and other resources
```

## Contributing a new skill

1. Create `skills/<skill-name>/` with a `SKILL.md` whose `name` matches the folder name.
2. Keep `SKILL.md` short: stance, when to load each reference, and response format. Put depth in `references/`.
3. Keep each skill self-contained: don't reference files in another skill's folder.
4. Write in English. Skills should reply in the user's language.
5. Describe methods in your own words; don't copy text from books.

## Disclaimer

These skills provide general guidance. They don't replace professional legal, tax, or financial advice.
