# Capability inventory

Compiled on 2026-11-13. The `2026-11-14` update clarified the boundaries of private routines. Version `2026-11-14.2` added the trade record and preserved existing procedures for closing prices, margin data, peers, average trade prices and protective references. Version `2026-11-23.1` distinguished multiday hypotheses from intraday signals, related position sizing to protection and clarified how to interpret margin balances. Version `2026-11-27` added official news checks before afternoon trading for positions held through lunch, retention of announced measures pending implementation, and process reviews that preserve agreed exits regardless of later prices.

See the [liquidity repair skill](../skills/liquidity-repair/SKILL.md) and [indicator glossary](../skills/liquidity-repair/indicators.md) for procedures. The `2026-11-23` pre-open collection method follows principles, audits required channels and screens by impact pathway. It covers more than sudden material adverse events. Fundamental checks during the holding window remain limited to such events.

This inventory covers research materials. It provides neither live data nor a general short-term framework for other markets. Analysis skills remain separate from data adapters. No adapters are included.

Ad hoc retrieval does not establish a packaged tool. The original inventory found no complete standalone retrieval and checking script for distribution, so none was included. Historical capabilities below refer to work performed during discussions. The scripts cannot be reconstructed in detail. This does not mean no data was retrieved.

## Historical tools

These capabilities were used previously. No installable packages or new programs accompanied this inventory.

| Capability | Prior use | Limits |
| --- | --- | --- |
| Public quote comparisons | Compared closing and intraday prices using Tencent quotes, Eastmoney quotes or daily bars, and Sina quotes. | Pages can lag, omit data or fail. Check key figures against two sources. No distributable script or official live terminal. |
| Closing volume | Around 15:15 Asia/Shanghai, checked completed daily OHLC, volume relative to the last 20 days, wicks and false breaks. | No frozen multiple. Originally alerts required a pattern. Daily three-stock volume comparison came later and is not deployed. |
| Morning margin data | Around 09:00, roughly 15 minutes either side, checked balances, purchases, repayments and net changes. The free-float ratio was supplementary. Exchange disclosures were primary, cross-checked with public sites such as Eastmoney and Tonghuashun. | T+1 data cannot show minute-by-minute flows. Mark unpublished data missing at the check time. Net repayment cannot identify forced liquidation. |
| Intraday structure | During trading on 2026-11-12, roughly every five minutes, checked peers on 5- and 15-minute intervals, protective references and intraday average trade prices. | Time-limited manual checks. Two five-minute bars remain unvalidated. Execution delays preclude relying on a hard stop. Historical state snapshots stay outside the repository. |
| Overnight and after-hours | Manually distinguished regular closes from after-hours quotes during the trade. | No live news connection. The pre-open skill now describes the method. |

No transferable broker interface was found. Exclude raw retrieval logs and temporary state files.

## Repository skills

Read all four skills under `skills/` from their respective `SKILL.md` locations in a complete clone. [Short-Term Dialogue Principles](../skills/short-term-dialogue-principles/SKILL.md) covers conversation only. The two observation skills define fields and judgments. The [live trade log](../skills/live-trade-log/SKILL.md) covers only recording executed trades and aggregating public reports. Cursor and other agents do not install these automatically. Copying the directories into a private skills folder breaks links to `../../docs`.

The original environment may have separate private copies. Cloning and updating the repository neither installs nor updates them. This table describes the original host.

| Private name on original host | Repository path | Relationship |
| --- | --- | --- |
| `liquidity-repair-trade-review` | [skills/liquidity-repair](../skills/liquidity-repair/SKILL.md) | The private version exists only on the original host under a different name and path. Clones include the linked repository version. |
| `pre-open-overnight-risk-check` | [skills/pre-open-overnight-risk-check](../skills/pre-open-overnight-risk-check/SKILL.md) | The private namesake is a separate file. The repository version was written on 2026-11-13, after the reported November 12 sale. It could not have guided that exit. |

The original environment has no corresponding private copies of `short-term-dialogue-principles` or the repository addition `live-trade-log`.

Keep evidence grading, average trade prices and protective references in the observation skills and [evidence contract](evidence-contract.md). Avoid splitting them into smaller skills.

## Reusable prompt conventions

These recurring checks belong in input and output conventions. They need no separate skills.

| Convention | Location |
| --- | --- |
| Cutoff, source status, facts, inferences and gaps, separate advice, self-reports and broker verification | [Evidence contract](evidence-contract.md), added with the inventory |
| Closing volume, margin data, peers, average trade prices, raising a protective reference and its first breach | Existing liquidity repair skill and indicator glossary, unchanged in this inventory |
| Cost basis, outstanding fees and excursions that cannot be formally calculated | [Review card](templates/review.md), with added evidence grades |
| Overnight checks before local intraday structure | Opening instructions in the two observation skills. Price and volume still require review. |
| One trade record, three distinct questions, append-only evidence | [Trade record](trade-record.md), `2026-11-14.2`. No additional skill. |
| Synthetic walkthroughs with missing data, unresolved windows, incompatible bases and a gap to limit down | [Synthetic examples](examples/synthetic/README.md). These contain no live quotes or test commands. |

Use explicit statuses instead of color codes. They include “structure acceptable, continue observing”, “weakening support”, “broken structure”, “insufficient data”, “check incomplete” (检查不完整), “plan not executable under current rules” and “cannot yet raise the protective reference”.

## Missing capabilities

| Gap | Limitation | Treatment |
| --- | --- | --- |
| Broker execution and fee verification | Performance audits require contract notes, precise fill times, sale fees and interest. | Leave unknowns blank in the review card. Trade records rely on self-reported fills. `scripts/live_log.py` validates the local ledger and aggregates public data only. It has no broker connection or trading role. |
| Distributable read-only data adapter | Past retrieval was ad hoc. No stable script is available to include. | Track as a future gap. Add no retrieval script or installation interface now. `scripts/hold_sell.py` performs offline decimal comparisons only. |
| Live news or intraday wires | Current practice checks pages opened by the cutoff. | Use external or overnight event observations in the pre-open skill. Add no listener or claim to predict extreme events. |
| Authorized official quote interface | Documented practice uses public web pages. | Replace sources only with authorization. Keep the output contract unchanged. |
| Out-of-sample tests after rules are frozen | One documented trade cannot establish an edge. | Keep this as a research process without a separate skill. |
| Private routines on the original host | The three private routines have no definitions in this repository. | Clones do not include them. Never export or modify them or record recipients or identifiers. |

The public configuration examples in the two observation skills show a nominal 08:30 pre-open start, margin checks around 09:00 and closing checks around 15:15, all Asia/Shanghai. These examples define no private routines and guarantee no completion times. Cloning creates none of the three routines.

See [four historical A-share repair observations](cases/2026-12-liquidity-observations.md).
