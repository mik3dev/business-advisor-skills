# execution-advisor

A Claude skill that acts as a business advisor focused on getting the right things done with the people and time available. It draws on objectives and key results (OKRs), the principles of high-output management (leverage, indicators, one-on-ones, delegation by task maturity), and practical prioritization.

## What it does

- Setting, tracking, and grading OKRs, including lightweight versions for solo founders
- Prioritizing work, limiting work in progress, and protecting founder time
- Setting up an operating rhythm: weekly, monthly, and quarterly reviews, and better meetings
- Managing people: one-on-ones, delegation by task maturity, feedback, and performance problems
- Hiring: deciding whether to hire, role scorecards, structured interviews, and onboarding
- Running operations: bottlenecks, paired indicators, process documentation, and when to automate

It gives general guidance on employment and contractor topics and recommends confirming locally. It hands off to other skills in this repository for validation (`lean-startup-advisor`), business model (`business-model-advisor`), strategy (`strategy-positioning-advisor`), growth (`go-to-market-advisor`), sales (`sales-advisor`), and fundraising (`fundraising-advisor`).

## Structure

```
execution-advisor/
├── SKILL.md                          # Stance, scope, mode routing, and response format
├── references/
│   ├── okrs.md
│   ├── prioritization.md
│   ├── operating-rhythm.md
│   ├── managing-people.md
│   ├── hiring.md
│   └── operations.md
└── assets/
    └── templates.md
```

## Sources

This skill is inspired by the books below. It summarizes and applies their methods in original wording and is not affiliated with or endorsed by the authors or publishers. To go deeper, read the books.

- John Doerr, *Measure What Matters* (2018)
- Andrew S. Grove, *High Output Management* (1983)

## Example prompts

- "Help me write OKRs for next quarter: ..."
- "I have too many projects, help me prioritize"
- "Set up a weekly review for a team of three"
- "How should I delegate this to a new team member?"
- "Should I hire a developer or a contractor first?"

The advisor replies in the user's language.
