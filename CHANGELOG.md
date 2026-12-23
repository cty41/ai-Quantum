# Changelog

This log tracks documentation changes only. The repository has no software release number or installation command. Entry notes are `2026-11-14.4`. The discipline is `2026-11-27`, following `2026-11-23.1` and the earlier public `2026-11-14.3`. See `2026-11-23` for pre-open collection. The hold-versus-sell comparison remains `2026-11-14.5` with its algorithm unchanged. Earlier discipline versions on November 14 were `2026-11-14.2` and `2026-11-14`.

## Unreleased

- Adopted English-first documentation. [README.md](README.md) is the English entry point, [README.zh-CN.md](README.zh-CN.md) is the Chinese entry point and [README.en.md](README.en.md) remains available for legacy links. Skills respond in the user's language unless another language is requested. The migration preserves historical versions and trading discipline.

## 2026-12-02

- Added [market-specific monitoring setup](skills/liquidity-repair/monitoring.md). After research, users can select morning news, intraday observations and afternoon news checks. Register A-share and Hong Kong selections separately by security and market calendar. Scheduling depends on the host.
- The [unified trade journal](docs/live-log/README.md) now covers all strategies by month, including pending classification, allocation of sold quantities and reconciled replacement of broker summaries.
- [Four observation timelines](docs/cases/2026-12-liquidity-observations.md) record contemporaneous benchmarks, the purpose of each level, invalidations and corrections.
- [New entry scenarios](docs/hold-sell-compare.md) now include round-trip costs per share and break-even win rates at different downside exit prices.
- The [liquidity repair template](skills/liquidity-repair/output-template.md) adds 30-day at-the-money IV for CSI 300 and ChiNext ETFs and two breadth measures with their own valid denominators. Record market divergence alongside individual stock triggers.

## 2026-11-29

- Added the [live trade log skill](skills/live-trade-log/SKILL.md) and [public trade journal](docs/live-log/README.md) for completed short-term A-share trades. Each public row then contained only date, symbol, name, side, fill price, integer strategy-subaccount weight and notes.
- Added `scripts/live_log.py add`, `report` and `scripts/test_live_log.py`. The local JSON ledger with shares and fees stays uncommitted in ignored `private/`. Public pages contained only report fields.
- Gross returns exclude fees. Net returns require commission, stamp duty and transfer fees. If any are missing, leave net returns blank and mark “check incomplete” (检查不完整). Holding periods use calendar days without an exchange calendar.
- Narrowed disclosure at that time. Detailed executions, share counts, amounts, itemized fees, accounts and total capital stayed outside the repository. Public data included side, execution price, strategy-subaccount weight and gross returns. The `2026-11-27` discipline remained unchanged.
- Updated AGENTS, README, maintenance notes and navigation for the fourth skill. Added `python3 scripts/test_live_log.py` to pre-commit documentation and scenario checks. Passing these checks does not validate trading performance.
- Sales may reference multiple purchases via `entry_ids` and repeated `--entry`. Trades are connected groups sharing purchases. Check T+1 for each referenced purchase and overselling by group. Legacy single-purchase `entry_id` records remain readable and serialize using `entry_id` for a single purchase. Added corresponding `scripts/test_live_log.py` cases.
- Published the first actual monthly page for [2026-11](docs/live-log/2026-11.md). The local ledger remained uncommitted in ignored `private/`. That publication excluded shares, amounts and fees. Incomplete fees left net returns blank and marked “check incomplete” (检查不完整).

## 2026-11-27

- Added a check of official policy and material news before afternoon trading for positions held through lunch. The morning check cannot cover midday releases. This check supplies information only. It cannot confirm a purchase, addition or continued holding or reverse a triggered exit. If skipped, include “check incomplete” (检查不完整) in the overall conclusion.
- Keep announced rules, policies and institutional changes on the holding-window calendar until effective or the position is closed. Once traded, the announcement ceases to be a new shock but stays on the calendar. Check again on the last trading day before implementation. Flag possible funding changes or advance positioning without confirming entry or continued holding.
- Reviews may record missed midday releases and premature calendar removals. Preserve agreed exits regardless of subsequent prices.
- Procedures appear in [liquidity repair](skills/liquidity-repair/SKILL.md) and [pre-open overnight risk checks](skills/pre-open-overnight-risk-check/SKILL.md). No scheduled tasks, adapters or order programs were added. The decimal scenario command stayed unchanged.

## 2026-11-23.1

- Separated multiday to multiweek liquidity repair hypotheses from intraday execution signals. A single loss of average price support or failed rally does not invalidate the entire hypothesis. Preset exits still apply. Never reverse triggered invalidations retrospectively or because a skill changed.
- Patience leaves the loss budget unchanged. Favor a smaller planned position with a wider, dated price structure. Never lower protection on the fly or average down to accommodate wider structure.
- Record the time exit and limited review points in the individual plan. Changing the window or end time requires a new user-approved version. Skill changes leave existing snapshots and active checks intact.
- Margin balances need not reach zero. For balance trends over roughly one to two years, record actual page counts and dates covered. Mark unclear coverage “check incomplete” (检查不完整). Distinguish the absolute decline from the ratio to free-float capitalization. That ratio cannot measure account leverage, collateral coverage or liquidation pressure. Historical percentile gives no probability of a bottom. A net principal decline cannot establish repayment turnover, sale proceeds or forced selling. Lower purchases or repayments may reflect easing pressure or weaker demand.
- Retained completed bars, peers, buying support, nearby resistance, T+1, whole lots, taxes, fees, slippage, financing interest and gaps. These practices lack backtesting and establish no edge. The decimal scenario command stayed unchanged.

## 2026-11-23

- [Pre-open overnight risk checks](skills/pre-open-overnight-risk-check/SKILL.md) added four collection principles, three standing topics, a required-channel audit and screening by impact pathway (strengthening, weakening or neutral). Include favorable official notices too. Check statements against the original words, context and first public release. Softer language cannot repeal rules. Support for a person cannot establish reinstatement.
- News first released after the cutoff belongs to the next pre-open window and counts as no omission. No weekend or intraday tasks, schedulers or adapters were added.
- Added the required-channel audit to the [output template](skills/pre-open-overnight-risk-check/output-template.md). Retained evidence fields, three questions and deduplication keys in one official template.
- Added Beijing Stock Exchange and CSRC notice boards to the [source guide](skills/pre-open-overnight-risk-check/sources.md), plus Cailian Press, Shanghai Securities News and Xinhua Finance for discovery. Candidate sources provide no connected adapters. Verify key conclusions against official originals.
- Synthetic acceptance cases 05–08 illustrate only the coverage audit and contain no actual quotes or notices. The discipline was still `2026-11-14.3` when written. One pre-open reference changed without altering the fundamentals boundary. After integration with `2026-11-23.1`, the discipline version became `2026-11-23.1` and collection still followed the current hypothesis and impact pathways.
- Aligned entry pages and [AGENTS.md](AGENTS.md) on principles, required-channel audits and impact screening, including favorable official notices. An unavailable required official board makes the entire check “check incomplete” (检查不完整). An inaccessible page cannot establish absence of risk. During the holding window fundamentals cover sudden material adverse events only and cannot confirm short-term entry. Entry notes stayed at `2026-11-14.4` without a separate discipline revision.

## 2026-11-14.5

- Added [hold versus sell now](docs/hold-sell-compare.md) using the existing benchmark of incremental net proceeds relative to selling now, independent of purchase cost. Added fields to the trade record and liquidity repair output template without creating a skill or changing entry or protective reference rules.
- `python3 scripts/hold_sell.py` uses decimal arithmetic for after-cost increments, a two-outcome break-even threshold, conditional increments under caller assumptions and sensitivity to assumed probability, upper boundary and slippage. Missing costs and probabilities never default to zero. Omitting probability still allows threshold calculation. Mark actual expectation “cannot estimate”.
- The two-outcome model omits expiry without either boundary being reached and cannot determine which boundary comes first. The real-world conclusion remains “check incomplete” (检查不完整). Break-even thresholds do not measure probability. Positive conditional increments cannot instruct continued holding.
- See [hold/sell examples](docs/examples/hold-sell/README.md). The 300308 prices are retrospective teaching examples without default status or broker verification. Run `python3 scripts/test_hold_sell.py`. Passing does not validate trading performance.

## 2026-11-14.4

- Clarified clone contents. The repository supports evidence-based A-share liquidity repair research, observation, pre-open risk analysis, trade records and review. It provides no quote or news adapters, live retrieval, broker connection, installed scheduler, automated trading, validated profits or automatic skill installation. The original host's three private routines are excluded. Source guide addresses serve as references only.
- Updated quick start to use [synthetic walkthrough 01](docs/examples/synthetic/01-complete-walkthrough.md), an example without current market advice. The ready-to-paste request uses actual repository paths and expects the same three answers already in the example.
- [AGENTS.md](AGENTS.md) maps tasks to existing skills and distinguishes repository and host capabilities. The discipline, `scripts/check_docs.py` and continuous integration stayed unchanged.

## 2026-11-14.3

- Added `python3 scripts/check_docs.py` to check relative links, skill front matter and sample YAML, skill names and directories, evidence and trade record fields, decimal arithmetic, synthetic conclusions, public text for total capital or account numbers and the presence of key facts in English and Chinese.
- The command tests itself with deliberately damaged temporary copies containing broken links, missing fields, incorrect lot conversions and approval of an incomplete synthetic example. These copies stay outside the repository.
- GitHub Actions runs the command on pull requests and pushes to `main` through [.github/workflows/docs-check.yml](.github/workflows/docs-check.yml).
- Passing provides neither performance validation nor out-of-sample testing. No quote or news adapters were added.

## 2026-11-14.2

- Adopted one [trade record](docs/trade-record.md) for pre-open checks, entry or observation, holding or exit, and review. Append checks without changing the plan snapshot or rewriting conclusions with later prices.
- Answer data, structure and execution separately. Conclusions include “check incomplete” (检查不完整), “structure acceptable, continue observing”, “plan not executable under current rules” and “cannot yet raise the protective reference”. English pages provide equivalent phrases.
- Evidence entries require source, retrieval time, as-of time, session, units, adjustment basis, excerpt and rule version. A missing or mixed basis makes the comparison of average trade price and price “check incomplete” (检查不完整).
- Added board, trading rule source, sellable quantity, order constraints, fee basis and financing interest basis to the plan card. Leave unknowns unresolved.
- Added “external or overnight event observations” to the pre-open template. Knowing of an overnight decline establishes neither an opportunity to sell at the high nor a requirement to sell at the open. No new news listener skill was added.
- [Synthetic walkthroughs](docs/examples/synthetic/README.md) include incomplete and unexecutable cases. Neither constitutes approval.
- Updated [docs/strategy.md](docs/strategy.md) to `2026-11-14.2`.

## 2026-11-14

- The owner chose the MIT license, copyright Frank Cheng, 2026. Redistribution must retain the copyright and permission notices. See [LICENSE](LICENSE).
- Documented supported use in a complete clone. Copying `skills/` ceased to be described as installation. Cursor and other agents do not automatically install `skills/*/SKILL.md`. [llms.txt](llms.txt) provides navigation only.
- For missing, stale or conflicting data or a required unresolved calculation basis, include “check incomplete” (检查不完整) in the overall conclusion and list affected judgments.
- Defined scope as A-share liquidity repair research over several trading days to several weeks. No validated edge, live data product, automated trading or general short-term framework for other markets is provided.
- Established the sequence of user inputs, evidence, entry or observation, holding or exit, and review. Later stages would use one trade record to assess data sufficiency and consistency, structural support for the hypothesis and execution under current rules separately. Those templates were still pending at this stage.
- The original environment's three private routines are absent from the repository and its clones.
- Updated [docs/strategy.md](docs/strategy.md) to `2026-11-14`. The discipline first appeared publicly on 2026-11-12. That date identifies initial publication only.

## Earlier public material

These dates already appeared on `main` before `2026-11-14` and are indexed here for reference.

- 2026-11-13 — liquidity repair skill, pre-open overnight risk checks, evidence contract, capability inventory, maintenance notes and one authorized trade history.
- 2026-11-12 — first public short-term observation discipline and blank plan and review templates.
