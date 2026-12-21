# sales-advisor

A Claude skill that acts as a business advisor focused on turning interested prospects into paying customers, mainly in B2B and complex sales. It draws on question-based discovery for large sales (situation, problem, implication, need-payoff), insight-led selling (teach, tailor, take control), and standard practice for qualification and pipeline management.

## What it does

- Designing the sales process, from founder-led sales to a repeatable playbook
- Defining the ideal customer profile and writing direct outreach and follow-ups
- Preparing and reviewing discovery calls that turn problems into explicit needs
- Building commercial insights and mapping buying groups in complex sales
- Qualifying opportunities and running pipeline reviews with observable stage criteria
- Handling objections, unblocking stalled deals, negotiating, and closing

It hands off to other skills in this repository for validation interviews (`lean-startup-advisor`), pricing and discounts (`business-model-advisor`), positioning (`strategy-positioning-advisor`), and marketing channels (`go-to-market-advisor`).

## Structure

```
sales-advisor/
├── SKILL.md                          # Stance, scope, mode routing, and response format
├── references/
│   ├── sales-process.md
│   ├── prospecting-outreach.md
│   ├── discovery-calls.md
│   ├── insight-selling.md
│   ├── qualification-pipeline.md
│   └── objections-closing.md
└── assets/
    └── templates.md
```

## Sources

This skill is inspired by the books below. It summarizes and applies their methods in original wording and is not affiliated with or endorsed by the authors or publishers. To go deeper, read the books.

- Neil Rackham, *SPIN Selling* (1988)
- Matthew Dixon and Brent Adamson, *The Challenger Sale* (2011)

## Example prompts

- "I'm about to start selling to ..., how should I structure my sales process?"
- "Write a first outreach email to a CFO at ..."
- "Prepare the questions for a discovery call with ..."
- "Review my pipeline: which deals should I focus on?"
- "The customer says it's too expensive, how do I respond?"

The advisor replies in the user's language.
