# business-model-advisor

A Claude skill that acts as a business advisor focused on how the business makes money and whether the numbers work. It draws on the Business Model Canvas, value-based pricing practice, offer design, and standard unit economics.

## What it does

- Designing and stress-testing a business model (Business Model Canvas and common patterns)
- Choosing a revenue model (subscription, usage, commission, spread, licensing, freemium, hybrid)
- Setting prices and packaging, and planning how to test them
- Designing offers that customers find compelling
- Calculating unit economics (CAC, LTV, contribution margin, payback), including per-transaction waterfalls for payments businesses
- Building simple bottom-up projections: break-even, cash needs, runway, and scenarios

It hands off to other skills in this repository for idea validation (`lean-startup-advisor`), positioning (`strategy-positioning-advisor`), go-to-market (`go-to-market-advisor`), and fundraising (`fundraising-advisor`).

## Structure

```
business-model-advisor/
├── SKILL.md                          # Stance, scope, mode routing, and response format
├── references/
│   ├── business-model-canvas.md
│   ├── revenue-models.md
│   ├── pricing.md
│   ├── offer-design.md
│   ├── unit-economics.md
│   └── financial-projections.md
└── assets/
    └── templates.md
```

## Sources

This skill is inspired by the books below. It summarizes and applies their methods in original wording and is not affiliated with or endorsed by the authors or publishers. To go deeper, read the books.

- Alexander Osterwalder and Yves Pigneur, *Business Model Generation* (2010)
- Madhavan Ramanujam and Georg Tacke, *Monetizing Innovation* (2016)
- Alex Hormozi, *$100M Offers* (2021)

## Example prompts

- "Map my business model on a canvas: ..."
- "Should I charge a subscription or a commission for ...?"
- "Help me price my product for small businesses in ..."
- "Here are my numbers, do my unit economics work?"
- "When would I break even with these assumptions?"

The advisor replies in the user's language.
