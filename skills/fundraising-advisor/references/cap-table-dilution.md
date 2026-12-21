# Valuation, dilution, and cap tables

## Basic formulas

- **Post-money valuation** = pre-money valuation + amount raised.
- **Investor ownership** = amount invested / post-money valuation.
- **Price per share** = pre-money valuation / fully diluted shares before the round (including the option pool if it's created in the pre-money).
- **New shares issued** = amount invested / price per share.
- **Dilution for existing shareholders** = ownership before × (1 − share of the company sold in the round).

Always work with **fully diluted** shares: all issued shares plus options, warrants, and the option pool.

## Example structure

```
Before round:  founders 10,000,000 shares (100%)
Option pool created pre-money: 1,000,000 new shares → 11,000,000 shares
Pre-money valuation: 4,000,000 → price per share = 4,000,000 / 11,000,000
Investment: 1,000,000 → post-money 5,000,000 → investor 20%
Founders: 10,000,000 / 13,750,000 total shares ≈ 72.7%
Pool: 1,000,000 / 13,750,000 ≈ 7.3%
```

Show the work step by step with the user's real numbers, and state the assumptions.

## SAFE and note conversion

At the next priced round:

- **Conversion price** = the lower of (cap / fully diluted shares as defined by the instrument) and (round price × (1 − discount)).
- **Shares received** = amount invested (plus interest for notes) / conversion price.
- For post-money SAFEs, ownership ≈ amount invested / post-money cap, before the new round's dilution.

Definitions vary between documents (what counts in "fully diluted", whether the new option pool is included). Read the actual document and flag the assumption.

## Liquidation waterfall

To see who gets what at an exit:

1. Pay debts and transaction costs.
2. Pay liquidation preferences in order of seniority (if non-participating, each investor takes the greater of the preference or their converted share).
3. Distribute the rest to common shareholders (and to participating preferred, if any) by ownership.

Model at least three exit values (low, medium, high). At low exits, preferences can leave founders with little or nothing even with a large ownership percentage.

## Planning across rounds

- Estimate cumulative dilution over the expected rounds (each round commonly sells a meaningful share of the company, plus pool top-ups).
- Check founders keep enough ownership to stay motivated through later stages.
- Raise enough to reach the next milestone with a buffer, but not so much that dilution is unnecessary.

## Keeping the cap table healthy

- One source of truth (a spreadsheet or a cap table tool), updated after every issuance.
- Founders' vesting and a founders' agreement in place early.
- Avoid many tiny investors with special terms; consider pooling small checks.
- Keep advisor equity modest and vesting.

If a spreadsheet or code tool is available, build the cap table there so the user can change assumptions.
