# Fundraising instruments

Early rounds commonly use instruments that delay setting a price (SAFEs and convertible notes); later rounds are usually priced equity rounds. Exact terms, standard documents, and legal treatment vary by jurisdiction, so always have a lawyer review them.

## SAFE (simple agreement for future equity)

An investor pays now in exchange for the right to receive shares in a future priced round.

- **Not debt:** no interest and no maturity date (in the common versions).
- **Valuation cap:** the maximum valuation at which the SAFE converts. If the next round is priced higher, the SAFE converts at the cap, giving the investor more shares.
- **Discount:** a percentage off the next round's price (for example, 20%).
- **Cap and discount:** if both exist, the investor usually gets whichever gives more shares.
- **Most favored nation (MFN):** if the company later issues SAFEs on better terms, this investor can adopt them.
- **Pre-money vs. post-money SAFE:** in a post-money SAFE, the cap includes all SAFEs, so each investor's ownership is fixed and dilution falls on the founders as more SAFEs are issued. Model this carefully.

## Convertible note

A loan that converts into shares in a future round.

- Same conversion mechanics as a SAFE (cap, discount).
- **Interest:** accrues and usually converts into shares too.
- **Maturity date:** if no round happens by then, the note may have to be repaid or renegotiated. That creates pressure.

## Priced equity round

Investors buy shares at a price per share set by an agreed valuation.

- Sets a clear **pre-money valuation** and creates a new class of preferred shares.
- Involves a **term sheet** with economic and control terms (see `term-sheets.md`).
- More legal work and cost, but cleaner ownership afterwards.

## Choosing

| | SAFE | Convertible note | Priced round |
|---|---|---|---|
| Speed and cost | Fast, cheap | Fast, cheap | Slower, costlier |
| Sets valuation now | No (cap only) | No (cap only) | Yes |
| Repayment risk | No | Possible at maturity | No |
| Governance terms | Few | Few | Many |
| Typical stage | Pre-seed, seed | Pre-seed, seed, bridge | Seed, Series A onward |

## Common mistakes

- Stacking many SAFEs with different caps without modeling the combined dilution.
- Ignoring that the cap acts like a valuation in practice.
- Signing notes with short maturities and no plan if the next round is delayed.
- Using templates from another country without checking local law.

Use the conversion math in `cap-table-dilution.md` to show the user what each instrument means in ownership.
