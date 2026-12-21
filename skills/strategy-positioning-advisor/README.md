# strategy-positioning-advisor

A Claude skill that acts as a business advisor focused on where the business competes and why customers choose it. It draws on product positioning practice, the kernel of good strategy, uncontested market creation (blue ocean), jobs to be done, and value proposition design.

## What it does

- Defining product positioning: competitive alternatives, unique attributes, value, target customers, and market category
- Uncovering jobs to be done and the forces that make customers switch
- Checking fit between the offering and customer jobs, pains, and gains
- Mapping competitors and alternatives, including informal ones and non-consumption, to find where to win
- Exploring uncontested markets with the strategy canvas and the four actions framework
- Building a business strategy: diagnosis, guiding policy, and coherent actions, and spotting bad strategy

It hands off to other skills in this repository for idea validation (`lean-startup-advisor`), business model and pricing (`business-model-advisor`), go-to-market (`go-to-market-advisor`), and fundraising (`fundraising-advisor`).

## Structure

```
strategy-positioning-advisor/
├── SKILL.md                          # Stance, scope, mode routing, and response format
├── references/
│   ├── positioning.md
│   ├── jobs-to-be-done.md
│   ├── value-proposition-fit.md
│   ├── competitive-analysis.md
│   ├── blue-ocean.md
│   └── strategy-kernel.md
└── assets/
    └── templates.md
```

## Example prompts

- "Help me position my product for ..."
- "Who are my real competitors if customers today use ...?"
- "What job are customers hiring my product for?"
- "Everyone in my market competes on price, how can I stand out?"
- "Review my strategy: ..."

The advisor replies in the user's language.
