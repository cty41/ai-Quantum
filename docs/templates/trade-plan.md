# Trade plan card

Copy this blank template for each observation or existing position that needs protection. Keep securities, peers, levels, intervals, dates, exposure and amounts specific to this case. Do not add them to the [strategy](../strategy.md).

Freeze the completed card as a snapshot of the applicable rule version. Record later rule changes in a new version. Append evidence and the three separate answers to the [trade record](../trade-record.md) at every check. Never rewrite this card or combine all three questions into one pass or fail.

This repository is public. Do not commit completed cards or include account identities, keys or private notification addresses. This template grants no authority to place orders or increase exposure. A protective reference guarantees no fill. Exit can be considered before price reaches it.

- Plan version:
- Date prepared:
- Holding window (several trading days to several weeks):
- Hypothesis for that window:
- Intraday execution signal, separate from the hypothesis:
- Limited set of review times:
- Time exit:
- Disconfirming evidence:
- Purpose — observation / protective reference for an existing position / other (specify)
- Security and market:
- Applicable board — unknown / specify. Never invent price limits for an unknown board.
- Trading rule source — page or rule text supplied by the caller. Mark “unverified” until checked.
- Sellable quantity — unknown / current amount
- Order constraints — minimum order unit, board price limits, price tick. Leave unspecified fields blank.
- Fee basis — never invent commission or stamp duty.
- Financing interest basis — write “none” if unfinanced or “unconfirmed” if uncertain. Never invent rates.
- Margin financing — yes / no. Omit account details.
- Planned position:
- Actual cost:
- Risk budget — more patience never increases this budget. Favor a smaller planned position for a wider structure. Do not lower the protective reference on the fly or plan to average down.
- Trading restrictions:
- Peers:
- Sampling interval:
- Planned quote time and trading session:
- Monitoring start:
- Monitoring end:
- Handling of lunch breaks and non-trading days:
- Stop conditions:
- Price adjustment basis:
- Quantity unit (shares or lots):
- Amount unit and currency:
- Data sources:
- Record location (no keys):
- Alert method (no private addresses or keys):

## Data verification

Check the symbol, trading date, quote time, session and delay. Separate regular closes, after-hours, overnight and cash-market-closed quotes. Use completed bars only. For missing, stale or conflicting quotes or an unresolved calculation basis needed for this judgment, include “check incomplete” (检查不完整) in the overall conclusion and list affected judgments. Never claim risk has been ruled out.

- Quote time:
- Trading session:
- Delayed quotes:
- Completed bars through:
- Missing items or source disagreements:
- Unavailable data that cannot be claimed as observed (minute path, order book, fund flows, etc.):

## Zones and peers

Give dated evidence for zones. A filled gap cannot establish that gaps always fill. Historical trading areas do not identify precise peaks in the distribution of holdings.

- Candidate support zone (levels and dates):
- Candidate resistance zone (levels and dates):
- Gaps and fill status:
- Heavy trading area before the sharp decline or broken base (possible recovery endpoint without a guarantee):
- Selling pressure — treat net margin repayment as T+1 lagging evidence only. Balances need not reach zero. Separate the absolute balance from its ratio to free-float market capitalization. This ratio cannot measure account leverage, collateral coverage or liquidation pressure. Historical percentile gives no probability of a bottom. A net decline in principal cannot establish repayment turnover, sale proceeds or forced selling. Lower purchases or repayments may reflect easing pressure or weaker demand. For a trend over roughly one to two years, record the number of pages actually reviewed and dates covered. If coverage is unclear, mark this item “check incomplete” (检查不完整).
- Buying support — check lighter volume on pullbacks, whether lows move lower, whether price breaks above the rebound high again and whether peers stabilize.
- Direction and relative performance of the stock, peers and index over the same interval:
- Nearby resistance:

## Entry, holding and exit

Assess each separately.

- New entry trigger (write “not assessed this time” if out of scope):
- Conditions for holding an existing position:
- Invalidation evidence:
- Candidate target (requires market support and carries no return promise):
- Time exit — changing the window or end time requires a new version and user approval. Skill updates leave this snapshot and ongoing checks unchanged.
- Execution limits — whole lots, price limits, T+1, gaps and whether minimum units can be split. If board price limits or minimum order units are missing, mark sale feasibility “check incomplete” (检查不完整). Do not claim execution is possible under current rules.
- Expected costs (slippage, taxes, fees and financing interest):
- Response if execution is impossible:

## Protective reference

Specify the structural confirmation method in advance. Raise the reference only after confirming a higher valid pullback low. Never follow every bar low mechanically or lower the reference to tolerate losses.

- Initial protective reference:
- Structural confirmation method:
- Current state — initial baseline / structure acceptable / weakening support / broken structure / insufficient data

Append a row for each update.

| Evidence time | Old value | New value | Basis |
| --- | --- | --- | --- |
|  |  |  |  |

## Selected checks

See the [liquidity repair skill](../../skills/liquidity-repair/SKILL.md). Keep unspecified choices unresolved. Never improvise a multiple.

- Closing pattern alert — single stock / skip
- Daily three-stock closing volume comparison — use / skip. This later extension has no deployed program.
- Average volume over the last 20 days — unresolved / specify whether today counts, whether suspensions count as zero or are skipped, and the adjustment basis
- Doji ratio — unused / specify the unvalidated ratio for this case
- Planned morning margin check time and tolerance:
- Peer window — 5 minutes / 15 minutes / other
- ChiNext Index — compare / skip

## Unvalidated parameters excluded by default

Treat the following only as unvalidated illustrations when discussed. They include confirmation by two consecutive five-minute bars, fixed 2R or 3R, a single price level, fixed five-minute checks and requiring a pullback after a breakout for confirmation.

- Adopt any of these as a rule this time? No / if yes, state that it remains unvalidated.
