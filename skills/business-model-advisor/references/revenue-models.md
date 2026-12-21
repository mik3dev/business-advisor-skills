# Revenue models

The revenue model is how the business charges. It should match how the customer perceives value and how the business incurs cost.

## Main models

| Model | How it charges | Fits when | Watch out for |
|---|---|---|---|
| **Subscription** | Recurring fee per period | Ongoing value, regular use | Churn; value must be felt every period |
| **Usage-based** | Per unit consumed (API calls, GB, transactions) | Value scales with usage; usage varies a lot between customers | Revenue unpredictability; customers fear surprise bills |
| **Transaction fee / commission** | % or fixed fee per transaction | The product sits in the flow of money or deals | Take-rate pressure from competitors; volume needed to cover fixed costs |
| **Spread / FX margin** | Difference between buy and sell price | Currency exchange, trading, liquidity | Transparency expectations, regulation, price comparison |
| **Licensing** | Fee for the right to use IP or software | B2B, white label, on-premise | Long sales cycles, support obligations |
| **Freemium** | Free base tier, paid upgrades | Low marginal cost, viral or network effects | Low conversion; cost of serving free users |
| **One-time purchase** | Single payment | Durable products, low ongoing cost | No recurring revenue; constant acquisition needed |
| **Services / setup fees** | Implementation, consulting, onboarding | Complex B2B products | Hard to scale; can mask a product that needs too much hand-holding |
| **Advertising** | Third parties pay for audience attention | Large, engaged audience | Needs massive scale; conflicts with user experience |
| **Hybrid** | Combination (base subscription + usage, or fee + spread) | Different segments value different things | Complexity that confuses customers |

## Choosing a model

Questions that help:

- **What is the value metric?** The unit in which the customer experiences value (seats, transactions, money moved, hours saved, revenue generated). Charging along that metric aligns price with value.
- **How does cost scale?** If cost grows with usage, a flat fee can become unprofitable for heavy users.
- **How predictable must revenue be?** Subscriptions help planning; usage models track value better.
- **Who pays?** In multi-sided models, decide which side pays, which is subsidized, and why.
- **What do customers expect in this market?** Breaking the norm can be an advantage or a barrier; treat it as a hypothesis.
- **What does the alternative cost?** The customer will compare against what they use today, including informal options.

## Fintech and payments notes

- Revenue often combines several sources: transaction fees, FX spread, interchange or float income, and subscriptions for premium features. Model each separately.
- Show the customer the **total cost** (fee + spread) when comparing with alternatives; that's how customers decide.
- Net revenue per transaction must subtract processing, network, liquidity, compliance, and fraud costs (see `unit-economics.md`).

## Testing a revenue model

- Ask about past spending on the problem, not hypothetical willingness to pay.
- Pre-sales, deposits, or paid pilots test the model directly.
- Offer two or three options and see which one customers choose.
- Changing models later is possible but costly; flag when a choice is hard to reverse.
