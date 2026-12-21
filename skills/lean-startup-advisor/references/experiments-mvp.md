# Experiments and MVPs

The MVP is the smallest version of the product that lets you go through the Build → Measure → Learn loop with minimum effort. Its purpose is to learn, not to impress. It may involve no code at all.

## MVP types, from cheapest to most expensive

| Type | What it tests | How | When to use it |
|---|---|---|---|
| **Problem interviews** | That the problem exists and hurts | Structured conversations (see `customer-interviews.md`) | Always, at the start |
| **Explainer video or demo** | Interest in the solution | Short video or clickable prototype + call to action | Products that are hard to explain or expensive to build |
| **Landing page / smoke test** | Measurable interest | Page with the value proposition + sign-up, waitlist, or deposit | Validate demand and messaging before building |
| **Pre-sale / letter of intent** | Willingness to pay | Sell before building, with a delivery date or refund | B2B, high-priced products |
| **Concierge** | That the solution solves the problem | Deliver the service by hand to a few customers, who know it | Before automating; to learn the real process |
| **Wizard of Oz** | That customers use the product as expected | Real interface, manual operation hidden behind it | Validate behavior without building the automation |
| **Single-feature product** | Retention and value of the core | The main feature, done well, without the rest | Once the above has shown positive signals |
| **Single-customer pilot** | Value in a real setting (B2B) | Implementation bounded in time and scope, with agreed success criteria | B2B sales, integrations |

Choose the cheapest option that actually tests the priority hypothesis. If a cheaper experiment could refute it, that one goes first.

## Designing the experiment

Use the experiment card in `assets/templates.md`. Rules:

- **Criteria set before launch.** Success and failure, with numbers. If they're set afterwards, it always "works".
- **One hypothesis per experiment.** If they're mixed, you can't tell what explains the result.
- **Behavioral metric, not opinion.** Sign-ups, payments, repeated use; not "they liked it".
- **Short timeframe.** Ideally 1 to 4 weeks.
- **Decision decided in advance.** Write down what you'll do if it works and what you'll do if it fails.

## Thresholds

There are no universal thresholds; help set them logically:

- Start from the business model: what minimum conversion makes the numbers work?
- Use industry benchmarks only as orientation, never presented as hard data.
- Prefer demanding thresholds: a lukewarm result should be treated as a weak signal, not a success.

## Minimum quality

A minimal MVP is not a sloppy product. What the customer does see (clarity, trust, the promised thing working) has to be right, especially in products where trust is central (payments, health, personal data). Cut scope, not seriousness.

## Common mistakes

- Building the full platform as the "MVP".
- Measuring what's easy to measure instead of what tests the hypothesis.
- Launching with no way to contact users to understand why they do what they do.
- Repeating the same experiment and expecting a different result without changing anything.
