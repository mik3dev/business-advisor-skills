# Business Advisor Skills

A collection of Claude skills that act as business advisors. Each skill turns a proven business method into a practical, step-by-step advisor you can use on your own projects.

The skills describe each method in their own words; they don't reproduce the text of any book.

## Skills

| Skill | Based on | What it helps with |
|---|---|---|
| [lean-startup-advisor](skills/lean-startup-advisor/) | Lean Startup, Lean Canvas, customer interviews | Validating ideas, designing experiments and MVPs, validation metrics, pivot-or-persevere decisions |
| [business-model-advisor](skills/business-model-advisor/) | Business Model Canvas, value-based pricing, offer design, unit economics | Business model design, revenue models, pricing, offers, unit economics, projections |
| [strategy-positioning-advisor](skills/strategy-positioning-advisor/) | Product positioning, good strategy, blue ocean, jobs to be done, value proposition design | Positioning, target market, differentiation, competitive analysis, business strategy |
| [go-to-market-advisor](skills/go-to-market-advisor/) | Bullseye channel testing, crossing the chasm, habit-forming products, growth experiments | Acquisition channels, messaging, launches, beachhead segments, retention, growth |
| [fundraising-advisor](skills/fundraising-advisor/) | Venture deal structure, investor practice, fundraising process | Whether to raise, funding sources, SAFEs and notes, term sheets, dilution, pitch decks, investor process |
| [sales-advisor](skills/sales-advisor/) | Question-based discovery for large sales, insight-led selling, qualification and pipeline practice | Founder-led sales, outreach, discovery calls, buying groups, pipeline, objections, closing |
| [execution-advisor](skills/execution-advisor/) | OKRs, high-output management, practical prioritization | Goals, priorities, operating rhythm, managing and delegating, hiring, operations |

Each skill has a clear scope and hands off to the others when a question belongs elsewhere, so they can be installed together without overlapping.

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
3. Keep each skill self-contained: don't reference files in another skill's folder. Refer to other skills by name in a "Scope and handoffs" section, and state in the description what the skill doesn't cover.
4. Write in English. Skills should reply in the user's language.
5. Describe methods in your own words; don't copy text from books.

## License

[MIT](LICENSE)

## Disclaimer

These skills provide general guidance. They don't replace professional legal, tax, or financial advice.
