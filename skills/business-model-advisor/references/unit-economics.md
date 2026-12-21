# Unit economics

Unit economics answer one question: **does each customer (or each transaction) make the business money, and how quickly?** If the unit doesn't work, growth makes things worse.

## Choose the unit

- **Per customer:** SaaS, subscriptions, B2B.
- **Per transaction or order:** payments, marketplaces, e-commerce.
- Sometimes both are needed (for example, per transaction and per active customer per month).

## Core metrics

- **ARPU / ARPA** = average revenue per user or account per period.
- **Contribution margin per unit** = revenue per unit − variable costs per unit (cost to serve, processing, support, payment fees, cloud costs that scale with use).
- **Gross margin %** = (revenue − cost of goods/services sold) / revenue.
- **Churn** = % of customers (logo churn) or revenue (revenue churn) lost per period.
- **CAC** = total acquisition spend (marketing + sales, including people's time when relevant) / new customers in the same period.
- **LTV** (simple) = ARPU × gross margin % / churn per period. Use the same period for all inputs.
- **LTV/CAC**: a common benchmark is 3 or more for a healthy model; treat it as guidance.
- **CAC payback (months)** = CAC / (monthly ARPU × gross margin %).

For early-stage projects with little data, use ranges and label them as assumptions.

## Transaction-based businesses

For each transaction, build a waterfall:

```
Gross revenue per transaction (fees + spread + other)
− Processing / network costs
− Liquidity or funding costs
− Compliance costs (allocated per transaction)
− Fraud and chargeback losses
− Customer support (allocated)
= Contribution per transaction
```

Then: contribution per active user per month = contribution per transaction × transactions per user per month.

## Reading the results

- **Negative contribution margin:** each sale loses money; fix price or cost before spending on growth.
- **Positive margin, LTV/CAC below 1:** acquisition costs more than customers return; change channels, improve retention, or raise price.
- **Healthy ratio but long payback:** the model may work but needs more cash than available; consider annual prepayment, cheaper channels, or financing.
- **Blended vs. per channel:** a good blended CAC can hide a channel that loses money; compute CAC per channel when possible.

## Sensitivity

Always show what happens when the key inputs move:

| Scenario | Churn | CAC | ARPU | LTV/CAC | Payback |
|---|---|---|---|---|---|
| Base | | | | | |
| Pessimistic | +50% | +50% | −20% | | |
| Optimistic | −30% | −30% | +10% | | |

The inputs that move the result the most are the ones to validate first.

## Common mistakes

- Leaving out founder or sales time from CAC.
- Using cumulative averages that hide worsening cohorts.
- Computing LTV with churn from a period too short to be meaningful.
- Ignoring the cost of free users in freemium models.
- Treating gross revenue as revenue in transaction businesses.
