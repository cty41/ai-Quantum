---
name: liquidity-repair
description: "Liquidity repair (流动性修复观察). Use for A-share close structure (收盘结构、收盘量能), prior-day margin financing (上一交易日融资、融资钝化), peers (同业同步), VWAP (成交均价), overnight shocks (隔夜消化), holds, exits (持有或退出), protective levels (保护参考) and review (复盘) over several trading days to weeks. Track announced rules pending effect and check official news before afternoon trading for positions held over lunch (午间补核). After research, support user-selected, separate A-share or Hong Kong monitoring (盘中逐股核验、盘前新闻、分市场监控、港股独立观察). Follow docs/strategy.md. Missing, stale, conflicting or unresolved-basis core evidence requires check incomplete (检查不完整) and affected judgments, never an all-clear. Manual procedure in a complete clone, without a live feed, deployed program or orders."
---

# Liquidity repair

Respond in the user's requested language, otherwise match the request. For Chinese requests use Chinese headings, questions and conclusions throughout. Use the bilingual labels in the [output template](output-template.md), including **检查不完整** for “check incomplete” and **尚不可上移保护参考** for “cannot raise the protective reference yet”. Preserve symbols, source excerpts, machine fields and units.

[Strategy](../../docs/strategy.md) governs decisions, the distinction between entry and holding, and unvalidated assumptions. This skill explains how and when to collect evidence and report failures.

This procedure has no validated edge, deployed quotes or alerts, or general short-term mandate across markets. Times below are historical plans, with no guarantee of delivery. Read from `skills/liquidity-repair` in a complete clone so `../../docs/` resolves. Do not copy the directory into a private skills folder as installation. Cursor and other ordinary agents do not automatically install `skills/liquidity-repair/SKILL.md`. Reading it creates no schedule.

See [coverage](coverage.md), [indicator definitions](indicators.md) and a [public example group](examples/yizhongtian.md) without positions or price levels. Dated prices in the [case study](../../docs/cases/300308-2026-11.md) apply to that case alone.

The original host's `liquidity-repair-trade-review` is a private copy with a different name and path. Cloning does not supply it. Use this directory and observe the [maintenance boundaries](../../docs/maintenance.md). Data adapters are separate and none are supplied. Editing these instructions leaves recorded plan snapshots and running checks untouched. Obtain user approval and record a new version for any change to the holding window or end time.

If an overnight review is also due, run the [pre-open check](../pre-open-overnight-risk-check/SKILL.md) first. Still check structure, volume and financing separately. Follow the [evidence contract](../../docs/evidence-contract.md) for cutoff, source status, caller-specified maximum data age (no validated default), facts, inferences and gaps. Distinguish suggestions, investor reports and broker verification. [Short-term dialogue principles](../short-term-dialogue-principles/SKILL.md) govern eliciting the hypothesis before interpreting prices and separating facts, explanations and decisions. They leave evidence and decision rules intact.

After research deliver conclusions first, then offer [market-specific monitoring](monitoring.md) in one invitation covering morning news, ten-minute intraday checks and news before afternoon trading. Allow selection of all or individual tasks. Verify and report all three statuses on activation or resumption. Use local evidence as specified there for directly selected Hong Kong stocks.

## Before starting

Write down the holding window and trade hypothesis **before any check below**. If either is missing, stop. Include **check incomplete** in the overall conclusion, list judgments that cannot be made, and never infer safety from indicators. “Unable to confirm” alone is insufficient.

Specify the security or group, adjustment basis, quantity units, 20-day window and handling of suspensions. Mark unresolved choices explicitly. Never invent a multiple to bridge a gap. See the [trade plan](../../docs/templates/trade-plan.md).

## Holding-window calendar and midday information

Keep formally announced rules, policies and arrangements on the observation calendar until they take effect or the position is closed. Trading since the announcement removes only its novelty. Maintain coverage through the intervening trading days, especially the last one before effectiveness. The calendar flags potential funding changes or advance positioning. It cannot confirm an entry, addition or hold, or cancel a triggered exit.

For a position held across lunch, recheck official policy and material news before afternoon trading. Prioritize original official releases. Use media only for leads. Report items affecting afternoon or overnight judgments separately from price structure. Macro news alone cannot confirm holding or adding. Neither the [morning check](../pre-open-overnight-risk-check/SKILL.md) nor price-only monitoring silent over lunch covers midday releases. If this check is unscheduled or missed, record an information gap, include **check incomplete** overall and list affected judgments. This skill creates no schedule.

On every intraday wake-up and manual retry, read and perform the [per-security check](monitoring.md#intraday-check). After the market snapshot, verify each security and reconcile the expected list before deciding whether to alert or remain silent.

## 1. Closing pattern alert (original procedure)

Check **one security after the close is final**. Ordinary days can pass silently. The daily three-stock comparison in section 2 is separate. The historical target was around 15:15 Asia/Shanghai, possibly a little earlier with a completed close. An unfinished daily bar cannot confirm anything.

Flag a close for attention only if **both** conditions hold, without fixed multiples.

- **Locally elevated volume.** Compare with the last few sessions and state whether volume is the highest in the latest 20 complete trading days.
- **Long lower wick.** Describe wick and body using [indicator geometry](indicators.md). No agreed ratio applies.

Downgrade the pattern if the upper wick is equally long or the close remains below the open. Avoid claiming a clean bottom. Next morning's financing data can overturn the interpretation. If the next day breaks that low on expanded volume, record the risk that the apparent reversal failed. Missing the pattern means only that no pattern alert is due. It proves neither safety nor qualification.

Include **check incomplete** overall and name affected judgments for missing volume, turnover or closing price, conflicting units, an unfinished close, or a required but unresolved 20-day, suspension, adjustment or doji convention. Never rule out risk on that basis.

## 2. Daily three-stock closing volume (extension)

From 2026-11-13, the requested extension called for comparing closing volumes for the three public examples after each trading day. It is separate from the original alert and has no deployed program or running job here.

Use the same day, units and 20-day method for all three. If any volume is missing or the method unresolved, include **check incomplete** for the group and list affected judgments. Two stocks cannot stand in for the third. This comparison gives no orders.

## 3. Morning margin financing

The historical target was about 09:00 Asia/Shanghai, plus or minus roughly 15 minutes. Mark unavailable data missing, never passed. One retry later the same morning is allowed. Record its time and deliver with the gap if still missing. Stop retrying.

Use **the previous trading day's** margin disclosure, usually complete only the next morning. This is T+1 lagged evidence, unsuitable for minute-by-minute fund flows.

**Easing** means net repayments no longer accelerate sharply against recent large net repayments, and large net purchases do not return as prices rise. It requires neither a daily decline nor a fixed amount. Large net purchases raise caution only and cannot justify entry.

- Net repayment cannot distinguish voluntary repayment, discretionary selling and forced liquidation. Falling balances alone neither prove liquidations are over nor signal a trade. Continued observation does not require a zero balance.
- Examine absolute balances and their ratio to float market capitalization separately. Shrinking float value can leave the ratio nearly unchanged. Prices move the denominator, so ratio changes need not match principal changes. The ratio measures neither account leverage, collateral coverage nor forced-selling pressure. Do not attribute a fraction of the price decline to liquidation from the balance change.
- A historical balance percentile gives no probability of a bottom. Net principal reduction differs from gross repayment turnover, sale proceeds and forced sales. Lower purchases, repayments or both can reflect easing pressure or weak demand. Exchange statistics exclude off-exchange leverage.

If the hypothesis depends on the balance trend, inspect roughly one to two years and record pages actually read and the earliest date reached. Incomplete pagination, mismatched dates or uncertain coverage require **check incomplete** overall for that judgment.

Prefer exchange disclosure and cross-check at least one public quotes page. See [candidate sources](../pre-open-overnight-risk-check/sources.md). There is no connected feed. On disagreement or nonpublication by the target time, list affected financing judgments and include **check incomplete** overall. Missing data cannot confirm easing.

## 4. Peers, VWAP and overnight digestion

Compare peers over the same completed intervals. Include direction and pullback highs and lows in the latest completed 5 and 15 minutes, beyond cumulative daily changes. All three weakening suggests sector pressure. Isolated weakness suggests divergence. A lone bounce cannot settle the question while the sector keeps making lows together. Flag unsupported new highs or clear underperformance versus the optional ChiNext Index.

Compute volume-weighted average price (VWAP) as turnover divided by shares traded after unit conversion. The position of price relative to VWAP only informs same-day holding or exit. No fill is assured. One loss of VWAP or one failed surge alone does not invalidate a multi-day to multi-week hypothesis. Retain any prewritten exit already triggered. Verify decline, stabilization and renewed strength separately on the actual minute path. Growing cumulative volume alone cannot demonstrate volume expansion. Keep separate checks for completed bars, peers, support, nearby resistance, T+1, lots, taxes, fees, slippage, financing interest and gaps.

No fixed 15- or 30-minute wait establishes digestion. If a scheduled macro or corporate event has yet to occur, short-term conditions remain incomplete. Examine three layers.

1. Are relevant overseas markets still deteriorating at an accelerating pace? They need not all rise, but accelerating deterioration remains an obstacle.
2. Are local peers still falling together?
3. Has the target stopped making new lows on a retest and strengthened again?

Separate change from the previous close from open-to-close performance. A positive gap alone shows no intraday support. Do not catch the first leg down after an overnight shock. Let a gap-up surge go if no invalidation level was written.

Separate regular and after-hours quotes. If a relevant asset rose in regular trading and weakened materially after hours, account for both the next day. Unverified rumors remain unverified and establish no change in orders or fundamentals. Apply [pre-open rules](../pre-open-overnight-risk-check/SKILL.md) for calendars, time zones and news cutoffs. Follow the midday procedure above for positions held over lunch.

## 5. Entry and existing positions

Write separate assessments.

**Entry** requires evidence of fading selling pressure, support on a retest, no accelerating deterioration in overnight conditions, a written invalidation level and enough remaining room to justify T+1, gaps, fees and financing costs. Neither the call auction nor the first rebound confirms entry alone.

**Holding or exiting** depends on whether this repair continues. Renewed strength after a pullback stops, higher pullback lows, stabilizing peers, lighter volume on declines and renewed volume on advances support continued observation. The case for exit strengthens on a break of the last valid pullback low without recovery on the bounce, loss of support after repeated failures at nearby resistance, synchronized peer weakness, or high-volume declines with weak rebounds. For existing positions, margin data can raise or lower caution but cannot independently trigger a sale. Patience cannot expand the written loss budget. Prefer smaller planned size for a wider structure supported by dated evidence. Never improvise a lower protective reference or treat averaging down as a substitute for wider structure. Record a time exit in the plan.

For incremental net proceeds from holding versus selling now, append a [scenario comparison](../../docs/hold-sell-compare.md). `python3 scripts/hold_sell.py` provides decimal arithmetic. Use the checklist above for structure. Neither sign of the result directs a hold or sale.

## 6. Protective reference

After an advance to a new high, raise the reference only after confirming a higher valid pullback low. Otherwise state **cannot raise the protective reference yet**. Record old and new levels, evidence time and rationale. Avoid mechanically trailing each bar low or lowering the level to tolerate losses. Keep triggered invalidations even after distinguishing multi-day hypotheses from intraday signals.

A first break below a confirmed reference may be reported immediately. Do not wait for another confirming bar. Two consecutive completed short bars are an unvalidated noise filter for discussing tentative stability or failure to reclaim. They cannot delay the first alert or establish an edge.

The reference flags deeper structural risk. Exit may merit consideration earlier. A fill at the level is never guaranteed. Reassess actual post-open structure after a gap.

## 7. Zones

Use dated trading areas relevant to this sell-off. Never infer required recovery from annual highs. Start with the range spanned by the open, close and high of the latest locally high-volume day. Next examine overlapping lows and closing bands over several sessions before the sharp decline. Earlier lost zones gain relevance only after price action supports the preceding layer. Verify whether nearby daily gaps have filled.

These are candidates without guaranteed targets or a volume-at-price distribution. Keep working levels on the private plan card, outside this repository. Mark them again with current dates at the next check.

## 8. Inputs, outputs and records

The caller supplies holding window, hypothesis, securities, cutoff, optional maximum data age, choice of original closing pattern or three-stock extension, and choices such as the 20-day window. This skill neither accesses accounts nor places orders.

Append the [output template](output-template.md) to the same [trade record](../../docs/trade-record.md). Keep entry or observation, holding or exiting, and review separate. Never rewrite previous judgments. Answer independently whether data are sufficient, current and comparable, whether structure still supports the hypothesis and whether the plan remains executable under current rules.

For missing, stale, conflicting or unresolved-basis core data, include **check incomplete** overall and list affected judgments. A blank adjustment basis or mismatch invalidates the VWAP comparison. Missing the official pre-afternoon news check for a position held over lunch also requires **check incomplete**. Neither absent patterns nor lack of financing easing establishes safety. Protective references never guarantee fills.

Use the [review card](../../docs/templates/review.md) for price differences and costs. Keep case prices out of general rules. Record missed announcements or premature removal of pending effective dates as process defects without rewriting agreed exits using later prices. [Synthetic walkthroughs](../../docs/examples/synthetic/README.md) contain no real quotes.

Effectiveness remains untested. Any future evaluation must first freeze rules and test out of sample across events and names, using only evidence available by each cutoff and accounting for T+1, slippage, taxes, fees, financing interest and failed fills.

## Two implied volatilities and market breadth

Keep each stock's existing approach, confirmation and first-invalidation criteria. Record market context for the same window in every observation. Promptly report the first break of a previously flagged low as invalidating that signal, even if implied volatility (IV) falls or its historical percentile is unknown. Answer the three questions using evidence available then.

If both 30-day IVs rise, the advancing share falls and the new-low share rises, tag a countertrend repair **stock repairing as market weakens** (个股修复与市场转弱分歧). If only some conditions hold, give each direction separately. Deliver independently established stock alerts even with missing context. Include **check incomplete** and affected context judgments in the summary. This descriptive combination has no measured win rate.

- **IV.** Fix the exact CSI 300 ETF and ChiNext ETF for each observation series. Use standard monthly options. Select the strike nearest spot. Use best bid/ask midpoints for calls and puts at that strike, estimate the forward by parity and solve for each expiry's IV. Assume zero interest by default. Record expiration time and actual calendar days remaining. Interpolate total variance linearly across 30 days. Show annualized percentages and changes in percentage points. Disclose stale, one-sided or crossed quotes, adjusted contracts and missing tenor coverage. See [offline formulas](../../scripts/market_context.py).
- **Percentiles.** Always report both 60- and 252-trading-day percentiles and coverage for each ETF. Use exactly the preceding 60 or 252 trading days, excluding observation day. Require one verified close IV per day for the same underlying, tenor and method. Intraday samples only serve current comparisons. Never substitute dates outside the window. For a complete window divide days with close IV at or below current IV by window length. Report valid days / window days separately. If coverage falls short or current IV is invalid, report that percentile as unknown (未知), include **check incomplete** and affected judgments, and compute other windows independently.
- **Realized volatility.** Through the previous trading day use 21 comparable adjusted closes of the same ETF for 20 daily log returns. Multiply sample standard deviation by √252. State cutoff date, basis and current IV less realized volatility in percentage points. This spread compares option pricing with recent realized moves. It cannot establish a panic bottom or predict direction. ETF IV does not set a stock's entry, size or borrowing limit.
- **Breadth.** Use Shanghai and Shenzhen A shares. Count price above comparable prior close as advancing. Include unchanged stocks in the valid denominator. Count a ten-minute new low only if the running daily low is strictly below the running daily low at window start. Match timestamps, trading dates and sessions per security. Report numerator, denominator and missing observations for each share. Separate confirmed suspensions and mark unknown status pending verification. With no earlier low at the open, use not applicable. Carry morning lows into afternoon trading and start the first full ten-minute window at reopening. Leave direction pending if the baseline is stale or coverage changes materially.

For each peer record its role (business comparable, sector buying interest, event risk or external benchmark), activation and replacement times. For each level record purpose (historical resistance, scenario exit assumption, candidate retest or confirmed protective reference), first annotation time, confirmation evidence and invalidation time. Append changes and retain original snapshots.
