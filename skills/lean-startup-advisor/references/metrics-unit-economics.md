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

## Unit economics

Review once there is revenue or when setting the price:

- **CAC** (customer acquisition cost) = acquisition spend in the period / new customers in the period. Include the cost of sales time when relevant.
- **ARPU** = average revenue per user in the period.
- **Gross margin** = (revenue − direct costs of serving the customer) / revenue.
- **Churn** = % of customers (or revenue) lost per period.
- **LTV** (customer lifetime value), simple approximation = ARPU × gross margin / churn for the same period.
- **LTV/CAC**: a common benchmark of 3 or more as a healthy signal; treat it as guidance, not law.
- **Payback** = CAC / (ARPU × gross margin), in months. It must be compatible with available cash.

When the user gives numbers, calculate explicitly and show the work. When data is missing, use assumptions labeled as such and show sensitivity (what happens if churn doubles, if CAC rises 50%).

## Metrics by business model

- **SaaS / subscription:** MRR, customer and revenue churn, expansion (upsell), activation, NRR.
- **Marketplace:** liquidity (% of listings or requests that convert), effective take rate, retention on both sides.
- **Payments / fintech:** active transacting users, transactions per user, net revenue per transaction after costs (processing, compliance, liquidity, fraud), fraud or chargeback rate.
- **E-commerce:** conversion, average order value, repeat purchase rate, logistics cost per order.

## Pricing

- Price is one more hypothesis: test it, don't guess it.
- Anchor on value to the customer and the alternative they use today, not just on cost.
- Charging early is one of the best ways to validate value.
