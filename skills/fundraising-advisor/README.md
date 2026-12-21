# fundraising-advisor

A Claude skill that acts as a business advisor focused on financing the business. It draws on how venture deals are structured, how investors think, and standard fundraising practice.

## What it does

- Deciding whether and when to raise, and comparing funding sources (bootstrapping, customer funding, grants, angels, venture capital, revenue-based financing, debt)
- Explaining instruments: SAFEs, convertible notes, and priced rounds
- Reviewing term sheets, separating economic and control terms and flagging harsh ones
- Modeling valuation, dilution, SAFE and note conversion, cap tables, and exit waterfalls
- Building and reviewing pitch decks and the founder's narrative
- Running an investor process: pipeline, outreach, meetings, due diligence, and closing

It explains concepts and trade-offs but doesn't give legal advice: it always recommends reviewing documents with a startup lawyer. It hands off to other skills in this repository for validation (`lean-startup-advisor`), projections (`business-model-advisor`), positioning (`strategy-positioning-advisor`), and growth plans (`go-to-market-advisor`).

## Structure

```
fundraising-advisor/
├── SKILL.md                          # Stance, scope, mode routing, and response format
├── references/
│   ├── funding-options.md
│   ├── instruments.md
│   ├── term-sheets.md
│   ├── cap-table-dilution.md
│   ├── pitch-deck.md
│   └── fundraising-process.md
└── assets/
    └── templates.md
```

## Sources

This skill is inspired by the books below. It summarizes and applies their methods in original wording and is not affiliated with or endorsed by the authors or publishers. To go deeper, read the books.

- Brad Feld and Jason Mendelson, *Venture Deals* (2011)

## Example prompts

- "Should I raise money now or keep bootstrapping?"
- "SAFE or convertible note for a pre-seed round of ...?"
- "Review this term sheet: ..."
- "How much of my company will I own after this round?"
- "Review my pitch deck outline"

The advisor replies in the user's language.
