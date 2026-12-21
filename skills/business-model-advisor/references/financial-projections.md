# Financial projections

Early-stage projections aren't predictions; they're a way to **make assumptions explicit and see what has to be true** for the business to work.

## Build bottom-up, not top-down

- **Top-down** ("the market is $1B, we'll take 1%") hides every real assumption. Use it only as a sanity check.
- **Bottom-up** starts from the drivers you control or can observe:

```
New customers per month = traffic or leads × conversion rate (per channel)
Active customers = previous active + new − churned
Revenue = active customers × ARPU (or transactions × revenue per transaction)
Variable costs = units × cost per unit
Fixed costs = team + tools + infrastructure + compliance + other
Monthly result = revenue − variable costs − fixed costs − acquisition spend
```

## Key outputs

- **Monthly revenue and costs** for 12 to 24 months (36 at most for early stages).
- **Break-even point:** the month (and the number of customers or transactions) at which monthly result reaches zero.
  - Break-even customers ≈ fixed costs / contribution margin per customer per month.
- **Cash need:** the lowest point of cumulative cash; that's the minimum money required to reach break-even.
- **Runway** = cash available / monthly net burn.

## Scenarios

Always build at least three: pessimistic, base, and optimistic, changing only a few key drivers (conversion, churn, ARPU, CAC, growth rate). Show which driver moves the result the most.

## Good practice

- One sheet of assumptions, clearly separated from calculations.
- Monthly granularity for the first year.
- State currency, and whether figures include taxes.
- In multi-currency or high-inflation markets, choose a base currency and note FX assumptions.
- Update projections with real data every month or quarter; the gap between plan and reality is a learning signal.
- If a spreadsheet or code tool is available, build the model there so the user can change assumptions.

## Warning signs

- Hockey-stick growth with no explanation of the driver behind it.
- Conversion or churn assumptions far better than anything observed.
- No acquisition costs, or fixed costs that never grow with the team.
- Break-even that depends on a market share the business has no plan to reach.

## Limits

These projections support decisions; they aren't accounting or tax statements. For formal financial statements, tax planning, or investor-grade models, recommend working with an accountant or financial professional.
