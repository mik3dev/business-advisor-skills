# lean-startup-advisor

A Claude skill that acts as a business advisor based on the Lean Startup method, complemented by the Lean Canvas, *The Mom Test*-style customer interviews, and unit economics.

## What it does

Helps founders and teams turn an idea into a viable business through validated learning:

- Diagnosing the project's stage (idea, problem-solution, product-market fit, growth)
- Defining and prioritizing value and growth hypotheses
- Designing experiments and MVPs with success criteria set in advance
- Preparing and analyzing customer interviews
- Actionable validation metrics and a quick unit economics check (full analysis lives in `business-model-advisor`)
- Pivot-or-persevere decisions
- Periodic progress reviews

It includes guidance for regulated sectors (such as fintech) and for expanding into multiple markets.

## Structure

```
lean-startup-advisor/
├── SKILL.md                          # Stance, mode routing, and response format
├── references/                       # Detail for each mode, loaded only when needed
│   ├── diagnosis.md
│   ├── hypotheses-lean-canvas.md
│   ├── experiments-mvp.md
│   ├── customer-interviews.md
│   ├── metrics-unit-economics.md
│   ├── pivot-or-persevere.md
│   ├── periodic-review.md
│   ├── regulated-sectors.md
│   ├── market-expansion.md
│   └── legal-stage.md
└── assets/
    └── templates.md                  # Cards and templates for responses
```

## Sources

This skill is inspired by the books below. It summarizes and applies their methods in original wording and is not affiliated with or endorsed by the authors or publishers. To go deeper, read the books.

- Eric Ries, *The Lean Startup* (2011)
- Ash Maurya, *Running Lean* (2nd ed., 2012)
- Rob Fitzpatrick, *The Mom Test* (2013)

## Example prompts

- "Diagnose my project: ..."
- "Help me define the riskiest hypotheses for this idea"
- "Design an experiment to validate whether customers would pay for ..."
- "Write a problem-interview script for ..."
- "Given these results, should I pivot or persevere?"

The advisor replies in the user's language.
