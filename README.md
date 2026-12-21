# Business Advisor Skills

A collection of Claude skills that act as business advisors. Each skill turns proven business methods from well-known books into a practical, step-by-step advisor you can use on your own projects.

The skills describe each method in their own words; they don't reproduce the text of any book. See [Sources](#sources) for the books behind each skill.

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

Each skill has a clear scope and hands off to the others when a question belongs elsewhere, so they work best installed together.

## Installation

### Any coding agent: `npx skills`

The [skills CLI](https://github.com/vercel-labs/skills) installs skills into Claude Code, Cursor, Codex, OpenCode, and many other agents. It detects the agents on your machine and asks where to install.

```bash
# Pick the skills and agents interactively
npx skills add mik3dev/business-advisor-skills

# Install every skill, for your user (available in all projects)
npx skills add mik3dev/business-advisor-skills --all -g

# Install a single skill
npx skills add mik3dev/business-advisor-skills --skill lean-startup-advisor

# List the skills in this repository
npx skills add mik3dev/business-advisor-skills --list
```

By default, skills are installed in the current project; `-g` installs them for your user. The CLI sends anonymous usage data; set `DO_NOT_TRACK=1` to turn it off.

### Claude Code: plugin marketplace

This repository is also a Claude Code plugin marketplace with one plugin, `business-advisor`, that bundles all seven skills. In a Claude Code session:

```
/plugin marketplace add mik3dev/business-advisor-skills
/plugin install business-advisor@business-advisor-skills
```

Or from your shell:

```bash
claude plugin marketplace add mik3dev/business-advisor-skills
claude plugin install business-advisor@business-advisor-skills
```

Skills installed this way are namespaced under the plugin, for example `business-advisor:lean-startup-advisor`. To receive updates, run `/plugin marketplace update business-advisor-skills`, or turn on auto-update for this marketplace under **Marketplaces** in `/plugin`.

### Claude app (web and desktop)

Each [release](https://github.com/mik3dev/business-advisor-skills/releases) includes one `.zip` file per skill. Download the skills you want and upload each one as a skill in the Claude app, if your plan or organization allows custom skills. Install all seven for the best results, since they hand off to each other.

### Manual

Copy a skill folder from `skills/` into your agent's skills directory, for example `~/.claude/skills/` for personal Claude Code skills, or `.claude/skills/` inside a project.

## Sources

These skills are inspired by the books below. They summarize and apply the methods in original wording and are not affiliated with or endorsed by the authors or publishers. To go deeper, read the books.

### lean-startup-advisor

- Eric Ries, *The Lean Startup* (2011)
- Ash Maurya, *Running Lean* (2nd ed., 2012)
- Rob Fitzpatrick, *The Mom Test* (2013)

### business-model-advisor

- Alexander Osterwalder and Yves Pigneur, *Business Model Generation* (2010)
- Madhavan Ramanujam and Georg Tacke, *Monetizing Innovation* (2016)
- Alex Hormozi, *$100M Offers* (2021)

### strategy-positioning-advisor

- April Dunford, *Obviously Awesome* (2019)
- Richard Rumelt, *Good Strategy Bad Strategy* (2011)
- W. Chan Kim and Renée Mauborgne, *Blue Ocean Strategy* (2005)
- Clayton M. Christensen, Taddy Hall, Karen Dillon, and David S. Duncan, *Competing Against Luck* (2016)
- Alexander Osterwalder, Yves Pigneur, Gregory Bernarda, and Alan Smith, *Value Proposition Design* (2014)

### go-to-market-advisor

- Gabriel Weinberg and Justin Mares, *Traction* (2015)
- Geoffrey A. Moore, *Crossing the Chasm* (1991)
- Nir Eyal, *Hooked* (2014)
- Sean Ellis and Morgan Brown, *Hacking Growth* (2017)

### fundraising-advisor

- Brad Feld and Jason Mendelson, *Venture Deals* (2011)

### sales-advisor

- Neil Rackham, *SPIN Selling* (1988)
- Matthew Dixon and Brent Adamson, *The Challenger Sale* (2011)

### execution-advisor

- John Doerr, *Measure What Matters* (2018)
- Andrew S. Grove, *High Output Management* (1983)

## Repository layout

```
business-advisor-skills/
├── .claude-plugin/
│   └── marketplace.json        # Claude Code plugin marketplace (one plugin with all skills)
├── .github/
│   ├── CODEOWNERS              # Maintainer reviews every change
│   ├── dependabot.yml          # Weekly updates for GitHub Actions
│   ├── pull_request_template.md
│   └── workflows/
│       ├── release.yaml        # Builds one .zip per skill on each release
│       └── validate-skills.yaml  # Checks every pull request
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
├── scripts/
│   └── validate_skills.py      # Skill checks, run locally and in CI
└── skills/
    └── <skill-name>/
        ├── SKILL.md            # Required: frontmatter (name, description) + core instructions
        ├── README.md           # Human-facing description of the skill and its sources
        ├── references/         # Optional: detailed guidance loaded on demand
        └── assets/             # Optional: templates and other resources
```

## Releasing

Push a version tag to build the release and attach one `.zip` per skill:

```bash
git tag v1.2.3
git push origin v1.2.3
```

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request: skills are instructions that AI agents follow, so every change is reviewed line by line.

## Security

To report a vulnerability, including a skill that could make an agent act against its user, follow [SECURITY.md](SECURITY.md). Please don't open a public issue.

## License

[MIT](LICENSE)

## Disclaimer

These skills provide general guidance. They don't replace professional legal, tax, or financial advice.
