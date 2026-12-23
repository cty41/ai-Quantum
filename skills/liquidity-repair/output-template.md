# Liquidity repair check record

Use with [the skill](SKILL.md), the [trade record](../../docs/trade-record.md) for shared fields and three questions, and the [evidence contract](../../docs/evidence-contract.md) for facts, inferences and gaps. Remove instructional notes from completed records. For Chinese output use the corresponding Chinese labels and values below and in the trade record.

Exclude account details, total capital, other holdings, secrets and local paths. This record gives no orders. A protective reference cannot guarantee a fill and need not be reached before considering exit.

Complete only the relevant section among entry or observation, holding or exiting an existing position, and review. For each other section write “not filled this time” (本次不填写) or refer to a prior append. Keep conclusions separate.

## Shared fields

- Record ID (记录编号):
- Rule version (规则版本): `2026-11-27` or the actual snapshot version. Preserve earlier versions including `2026-11-23.1` and `2026-11-14.3`.
- Stage: Entry or observation / Hold or exit / Review
- Holding window (持有窗口):
- Price hypothesis (价格假设):
- Evidence cutoff (证据截止), as of in original zone and Asia/Shanghai:
- Actual delivery time in original zone and Asia/Shanghai:
- Sellable quantity (当前可卖数量): unknown / quantity. Never guess.
- Protective reference (保护参考): not established / current value. Supporting completed structure and evidence time:
- Open gaps (未关闭缺口): blocking / non-blocking / none
- Plan snapshot version: reference only, preserve snapshot
- Caller-specified maximum data age: unspecified / value for this check

## Three questions

Answer separately. A blocking gap precludes both a new-entry pass and an executable verdict.

- Data: data are sufficient, fresh, and consistent in basis / check incomplete. Affected judgments:
- Structure: structure still supports continued observation / structure has weakened / structure has failed / structure not assessed this check / cannot raise the protective reference yet
- Execution: the written plan is executable under current rules / plan not executable under current rules / check incomplete
- Overall:
- Blocking gaps:
- Non-blocking gaps:

Chinese verdicts for the same fields, in the same order:

- 数据：数据足够、仍新且口径一致 / 检查不完整。受影响的判断：
- 结构：结构尚可，可继续观察 / 结构转弱 / 结构破坏 / 本次未评估结构 / 尚不可上移保护参考
- 执行：按现行规则可以执行所写计划 / 计划按现行规则不可执行 / 检查不完整
- 总结论：

Include **check incomplete** (检查不完整) overall for missing, stale or conflicting data, blank adjustment basis or unresolved required conventions such as the 20-day window. List affected judgments. Never infer safety. Unspecified board price limits or minimum order unit leave sale feasibility **check incomplete**.

## Evidence item

Repeat for each core datum. Mark inapplicable fields “not applicable”.

- Name:
- Source URL (来源 URL) or official page identifier:
- Retrieved at (检索时间):
- Data as-of (数据 as-of):
- Session (会话): regular close / after hours / futures / closed-market quote / other (specify)
- Units (单位):
- Adjustment basis (复权) or corporate actions: blank means **check incomplete** for comparison of price with VWAP
- Excerpt (摘录) or data fragment:
- Rule version:
- Source status: direct page opened / authorized source actually opened this run / snippet or cache only / missing / conflicting sources / no independent recheck this time

## Entry or observation (入场或观察)

- Selling pressure: use lagged evidence such as prior-day financing only. Missing financing means **check incomplete**, never confirmed easing. Outstanding balances need not reach zero. Separate the absolute balance and ratio to float value. The ratio measures neither account leverage nor forced-sale pressure. Unknown pagination coverage leaves the judgment **check incomplete**.
- Support on retest:
- Is the overnight shock still worsening?
- Invalidation level already written?
- Does remaining room justify T+1, gaps, fees and financing costs?
- New purchase: not assessed / conditions incomplete / never mark passed with a blocking gap

Neither the call auction nor the first rebound alone confirms entry.

## Hold or exit (持有或退出)

Continued holding does not establish suitability for a new entry at this price.

- Days-to-weeks hypothesis and separate intraday execution signal: a single loss of VWAP or failed surge alone does not invalidate the entire hypothesis. Keep triggered exits.
- Is this repair still continuing?
- Has the case for exit strengthened?
- Protective reference: maintain / raise / cannot raise the protective reference yet. For a raise record old value, new value, evidence time and basis.
- First break: a break below a confirmed protective reference may be flagged immediately. Never defer for two short bars.
- Gap or limit down: never assume a fill at the reference.
- Announced arrangements pending effect: record effective dates and whether they remain on the calendar, or “none”. Trading since announcement cannot justify removal. The calendar confirms neither entry nor holding.
- Held over lunch: official news rechecked before afternoon trading / missed. A miss leaves an information gap and requires **check incomplete** overall. The check cannot signal buying, adding or holding, or cancel a triggered exit.

## Holding versus selling now

If unused write “not filled this time”. Follow the [scenario comparison](../../docs/hold-sell-compare.md) for definitions. Preserve the plan snapshot and the separate structural assessment.

- Append ID and evidence cutoff:
- Sell-now price assumption: category (observed / caller assumption / stress scenario), source, retrieval time, as-of, session, units, adjustment basis
- Upper and lower boundaries: same categories and provenance. Mark omitted probability “not supplied”.
- Probability if supplied: caller assumption / stress scenario / experience-based estimate / observed source. Experience alone provides no measured win rate.
- Shares, sellable quantity, board limits specified, minimum order unit, T+1 and whether gaps or limits preclude fills at stated prices:
- For sales now and later: commission rates, minimum commissions, tax rates, per-share slippage and incremental financing interest. Preserve unknowns. Identify any zero-cost teaching exercise.
- Neither boundary reached by window end: unresolved
- Order if both touched: unresolved
- Arithmetic: incremental net proceeds and break-even threshold. A threshold gives no estimated probability.
- Evidence:
- Structure: structure not assessed this check / recorded separately
- Execution:
- Overall: include **check incomplete** for incomplete evidence or model. If true expectation cannot be estimated write “cannot estimate” (无法估计). A positive conditional increment gives no instruction to hold.

## Review (复盘)

Use the [review card](../../docs/templates/review.md) for details. Preserve the plan snapshot.

- Price difference relative to stated costs and fills: no audited net P&L with fees unknown
- Were the rules then in force followed?
- Rule changes: none / propose new version. Preserve older snapshots and keep later market data out of earlier conclusions.
- Process defects: none / missed midday release / prematurely removed pending effective date. Never rewrite an agreed exit using later prices.

## Wording check

- Does the overall conclusion include **check incomplete** when required?
- Did wording imply a guaranteed fill or require waiting for the protective reference?
- Did information learned after the cutoff change earlier statements?
- Did any order instruction or claim of new-entry approval appear?

## Market context required in every observation

| ETF (include code) | 60-day percentile and valid days / 60 | 252-day percentile and valid days / 252 | 20-day realized volatility, cutoff and adjustment basis | IV less realized (percentage points) | Historical sources, gaps and affected judgments |
| --- | --- | --- | --- | --- | --- |
| CSI 300 ETF | | | | | |
| ChiNext ETF | | | | | |

Fill each window independently. With insufficient samples, retain coverage and mark the percentile unknown. Include affected judgments under **check incomplete** overall and record independently established stock signals as usual.

| Cutoff | CSI 300 ETF / ChiNext ETF 30-day IV and change since last check | Advances / valid stocks | Ten-minute new lows / comparable stocks | Suspensions, missing data and sources |
| --- | --- | --- | --- | --- |
| | | | | |

Stock status, agreement or divergence with market, judgments affected by gaps:

- Comparator role, activation time, replacement time and reason:
- Level purpose, marking time, confirmation or invalidation time and evidence:

## Intraday coverage per round

Scheduled time / actual time / market and trading session: ____. Securities due ____, quoted this round ____, signal checks completed ____.

| Market and code | Quote time, price and source | VWAP, retest volume and price, flagged low | Time-aligned peers, applicable financing, room to resistance | Approach / confirmation / first invalidation / checked without trigger / check incomplete | Gaps and affected judgments |
| --- | --- | --- | --- | --- | --- |
| ____ | ____ | ____ | ____ | ____ | ____ |
