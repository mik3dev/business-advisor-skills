# Metrics and unit economics

## Actionable vs. vanity

A metric is **actionable** if it shows a clear cause-and-effect relationship and helps make a decision. It's a **vanity** metric if it goes up almost no matter what and feels good without telling you anything useful.

| Vanity | Actionable equivalent |
|---|---|
| Total registered users | % of sign-ups who activate in their first week |
| Website visits | Conversion rate from visit to sign-up or payment |
| App downloads | Day-7 and day-30 retention by cohort |
| Total transaction volume | Transactions per active user per month and % of users who repeat |
| Followers | Customers acquired through referrals |

Metrics should also be **accessible** (the team understands them) and **auditable** (the data can be checked, ideally by talking to the users behind it).

## AARRR funnel

Useful for locating where people drop off:

- **Acquisition:** they arrive.
- **Activation:** they have a first experience of value (define what the "value moment" is).
- **Retention:** they come back.
- **Revenue:** they pay.
- **Referral:** they bring others.

In early stages, retention is the most important signal of value.

## Primary metric by stage

- **Idea / problem-solution:** commitments obtained and activation.
- **Product-market fit:** cohort retention.
- **Growth:** LTV/CAC ratio, payback, and growth rate.

Choosing one primary metric at a time avoids chasing everything.

## Cohorts

Group users by arrival date (week or month) and compare their behavior over time. This shows whether product changes improve the experience of new users, which cumulative totals hide. A retention curve that flattens at a non-zero value signals that a group found value.

## Unit economics: quick check

During validation, a rough check is enough to know whether the model could work:

- **Contribution per customer or transaction** = revenue − variable cost to serve. If it's negative, growth only adds losses.
- **LTV/CAC** (simple LTV = ARPU × gross margin / churn): a common benchmark is 3 or more; treat it as guidance.

For a full analysis (CAC by channel, payback, transaction waterfalls, sensitivity, projections, break-even), hand off to `business-model-advisor` if it's available.

## Metrics by business model

- **SaaS / subscription:** MRR, customer and revenue churn, expansion (upsell), activation, NRR.
- **Marketplace:** liquidity (% of listings or requests that convert), effective take rate, retention on both sides.
- **Payments / fintech:** active transacting users, transactions per user, net revenue per transaction after costs (processing, compliance, liquidity, fraud), fraud or chargeback rate.
- **E-commerce:** conversion, average order value, repeat purchase rate, logistics cost per order.

## Pricing in validation

- Price is one more hypothesis: test it, don't guess it.
- Charging early is one of the best ways to validate value.
- For setting prices, packaging, and offer design, hand off to `business-model-advisor` if it's available.
