# go-to-market-advisor

A Claude skill that acts as a business advisor focused on how the business reaches customers and grows. It draws on systematic channel testing (the bullseye approach), the technology adoption lifecycle and crossing the chasm, habit-forming product design, and growth experimentation.

## What it does

- Choosing and testing acquisition channels with small, measurable experiments
- Turning positioning into messaging for websites, ads, and outreach
- Planning soft launches, public launches, and relaunches
- Moving from early adopters to mainstream customers by choosing and dominating a beachhead segment
- Improving activation and retention with habit loops, ethically
- Running a growth experiment process and building growth loops and referral programs

It hands off to other skills in this repository for idea validation (`lean-startup-advisor`), business model and pricing (`business-model-advisor`), positioning (`strategy-positioning-advisor`), and B2B sales (`sales-advisor`).

## Structure

```
go-to-market-advisor/
├── SKILL.md                          # Stance, scope, mode routing, and response format
├── references/
│   ├── channel-selection.md
│   ├── messaging.md
│   ├── launch-plan.md
│   ├── crossing-the-chasm.md
│   ├── retention-habits.md
│   └── growth-experiments.md
└── assets/
    └── templates.md
```

## Sources

This skill is inspired by the books below. It summarizes and applies their methods in original wording and is not affiliated with or endorsed by the authors or publishers. To go deeper, read the books.

- Gabriel Weinberg and Justin Mares, *Traction* (2015)
- Geoffrey A. Moore, *Crossing the Chasm* (1991)
- Nir Eyal, *Hooked* (2014)
- Sean Ellis and Morgan Brown, *Hacking Growth* (2017)

## Example prompts

- "Which acquisition channels should I test for ...?"
- "Write the messaging for my landing page based on this positioning: ..."
- "Plan the launch of my product in ..."
- "My first customers love it but new ones aren't coming, what's wrong?"
- "Users sign up but don't come back, how do I improve retention?"

The advisor replies in the user's language.
