# Short-term observation discipline

- Version: 2026-11-27
- [History](../CHANGELOG.md). First published on 2026-11-12. Previous editions were 2026-11-23.1 and 2026-11-14.3. Entry notes remain at 2026-11-14.4, scenario comparison at 2026-11-14.5 and pre-open collection at 2026-11-23.
- This original research and data-checking process covers observation, protective references and review over several trading days to several weeks.
- No rules frozen in advance have passed a multi-event, multi-security, out-of-sample test with costs. Do not claim profitability or automate execution.

Sections 1–8 define agreed, versioned decision boundaries and check order. Section 9 lists unvalidated manual choices. Section 10 explains why external trading rules are excluded. Analysis and alerts confer no authority to place orders or increase exposure. Leave material unknowns open.

## 1. Scope

Study A-share liquidity repair after a sharp fall, protect existing positions and review closed trades. No edge, live data service, automatic trading or general cross-market applicability has been established. Identify any overseas names as specific anchors or peers. The original host's three private routines are absent from a clone. Data adapters would be separate work and none ship here.

Use one [trade record](trade-record.md) in this order.

1. User input — window, thesis, security and cutoff.
2. Evidence — verify sources and completed prices.
3. Entry or observation — test selling pressure, support and remaining room against the written conditions.
4. Hold or exit — assess existing positions only.
5. Review — append after the trade ends.

At each check answer separately whether data are sufficient, fresh and consistent, whether structure still supports this thesis, and whether the plan remains executable under current rules. Never collapse these into one pass.

Keep long-term value research outside this repository. Form independent hypotheses. Improving long-term earnings cannot confirm a short-term price move, and a bounce cannot prove value. Separate storage, one successful trade and frequent intraday sampling establish no statistical advantage. Checking at intervals does not convert a multi-day position into high-frequency trading.

An undervaluation or overselling observation also needs an explicit horizon and hypothesis, price structure, peers and risk constraints. Neither a large decline nor cheap valuation establishes entry or a separate validated method.

Record the multi-day thesis separately from today's execution signals. Losing intraday volume-weighted average price (VWAP) or one failed rally alone need not invalidate the whole thesis. Apply prewritten exits. Preserve triggered invalidations across skill edits and later reformulations of the thesis.

## 2. Fundamentals during the holding window

Check for sudden material adverse developments inside the window. Never dismiss one because structure looks strong. Do not silently require long-term earnings revisions to stabilize or supply constraints to ease before entry.

Use the [pre-open check](../skills/pre-open-overnight-risk-check/SKILL.md) for calendars, overseas sessions and news relevant through an explicit impact chain. Include favorable official notices too. News supplements pressure, peers and support. Collection is unvalidated and supplies no live feed.

Morning coverage ends at its cutoff. For positions held through lunch, [recheck official policy and material news](../skills/liquidity-repair/SKILL.md) before afternoon trading. This information check cannot confirm a buy, addition or hold, or reverse an exit already triggered. If missed, include **check incomplete** and identify affected judgments.

Keep announced rules, policies and institutional changes on the calendar until effective or the position is flat. Trading the announcement removes novelty only. Watch the final trading day before implementation for positioning and funding changes. The reminder cannot confirm entry or holding and does not broaden the fundamentals test.

Measure remaining room against historical trading zones before the fall. Do not infer a target from future earnings.

## 3. Write the assignment first

Create a [plan](templates/trade-plan.md) for each observation. Include the window, multi-day thesis, distinct intraday signals, finite review times, time exit, disconfirming evidence, purpose (observation, review or protection), security and market, planned size, actual cost, financing, risk budget and trading restrictions.

Keep names, peers, zones, sampling intervals, dates, record location and alert method specific to the case. Mark missing material inputs explicitly.

## 4. Verify data and sessions

Check symbol, trading date, quote time, session and delays. Separate regular close, after-hours, overnight and quotes while cash markets are shut. Cross-check critical anomalies independently. Align adjustment, shares versus lots, turnover units and currency. Compute VWAP as traded value divided by shares traded after conversion. Never substitute an arithmetic average of sampled prices.

Only completed bars confirm. A forming bar or live tick can warn. Never claim unseen minute paths, order books or flows.

For missing, stale, asynchronous or conflicting evidence or unresolved conventions needed by a judgment, include **check incomplete** (Chinese **检查不完整**) in the overall result and list affected judgments. This includes the 20-day window, suspensions, price adjustment and doji ratios when relevant. Lower confidence or “cannot confirm” alone is insufficient. Never rule out risk.

## 5. Zones, price, volume and peers

Assess fading supply, continuing support and room to historical zones together.

### 5.1 Mark zones before reading reactions

Use dated trading areas, prior highs and lows, and gaps. Check whether gaps have filled. These are candidate resistance and support zones with no guarantee of a return or fill. Require market evidence at the nearer zone before giving the next more weight. Build the sequence from dated trades around this decline using the [skill](../skills/liquidity-repair/SKILL.md). Do not import case levels into general rules.

Without volume by price, a daily bar cannot reveal positions accumulated at each price or a precise concentration peak. Never raise a target on an already filled gap or infer one from the year's high or a fixed retracement fraction.

### 5.2 Selling pressure, support and room

Look for net margin repayments to stop accelerating materially relative to recent large repayments, and for bad news to stop producing persistent new lows. For stabilization, check also that rallies have not brought back large net margin buying. Repayments need not shrink daily. There is no fixed amount. Heavy net buying warrants caution only.

Margin balances usually become available the next morning for the previous trading day (T+1). They provide lagged corroboration only. They cannot reveal minute flows or independently confirm exhaustion. Net repayment cannot distinguish voluntary repayment, discretionary sales and forced liquidation. A falling balance cannot establish that liquidation is over. Continued observation does not require zero balance. See the [skill](../skills/liquidity-repair/SKILL.md) for fields, the planned check around 09:00 and blocking missing data.

When relying on balance trends, inspect about one to two years and record actual pages read and date reached. Unfinished pagination, mismatched dates or uncertain coverage require **check incomplete** for that judgment. Separate absolute balances from balances relative to free-float market value. Price changes move the ratio independently of principal. It measures neither account leverage, collateral ratios nor liquidation pressure. Historical percentiles give no bottom probability. Net principal reduction differs from gross repayment turnover, sale proceeds and forced selling. Falling purchases, repayments or both may reflect easing pressure or weak demand. Do not infer which from the decline alone.

Support is a sequence. Volume contracts on a pullback, lows hold, price clears the rebound high again and peers stabilize. One isolated rally is insufficient. A lighter pullback followed by a heavier rise is conditional evidence without proof of causality.

Use prior concentrations of trading and broken bases as candidate endpoints. Measure risk at failure of current support. Require market confirmation for both.

### 5.3 Peers and volume

Compare direction, pullback highs and lows, and relative performance for the security, peers and index over matched intervals. Separate synchronized strength, broad weakness and isolated weakness. Daily percentage changes alone do not show this.

Verify decline, stabilization and renewed strength separately against actual minute paths. A single touch cannot confirm a level. Compare adjacent completed intervals of equal length or comparable historical observations at the same clock time. Rising cumulative volume alone is insufficient.

## 6. Entry, holding and exit

Write entry trigger, invalidation, candidate target, time exit, size and fill constraints separately each time. Continued holding never implies a new entry at today's price. Do not loosen entry conditions to spend the budget or add near resistance. Patience cannot increase the written loss budget. Prefer smaller planned size for a wider structure supported by dated evidence. Never lower protection on the fly or average down to justify wider risk.

Record finite reviews and the time exit in the plan. Changes to window or end time require user approval and an appended version. Skill edits change neither schedules already running nor frozen snapshots.

Never tighten a stop, ignore nearby resistance or inflate a target to manufacture a reward/risk ratio. Ratios describe scenarios only. Take-profit reasoning turns on continuing repair rather than a fixed gain. A failed reclaim requires a break, a blocked rebound and renewed weakness. A single print cannot establish it.

For entry assess pressure, pullback support, whether overnight shocks are still worsening, and whether remaining room after defining invalidation compensates for T+1, gaps, fees and financing. Neither the auction nor first bounce confirms entry. For holdings check whether repair continues. See the [operating checklists](../skills/liquidity-repair/SKILL.md).

Compare holding with selling now using future upside and downside from here. Original cost is not the baseline. Never invent probabilities. A break-even threshold is conditional. Raising the target lowers the computed threshold without proving that holding is better. Repeatedly relaxing the exit while waiting changes the comparison itself.

Use the [decimal comparison](hold-sell-compare.md) for fields and two-outcome scenarios only. Even with incomplete evidence one may illustrate the arithmetic, retaining **check incomplete** or **cannot estimate** for the real decision. Positive conditional increments confer no instruction to hold and create no entry or protection rule.

### 6.1 Trading rules and failed fills

Respect market rules. Account separately for A-share T+1, lot sizes, daily limits, gaps, taxes, fees, slippage and any margin interest. Record board-specific limits and minimum order size each time. Either missing makes sale feasibility **check incomplete** and prevents an executable verdict. A trigger guarantees neither a fill nor a loss cap. After a gap or limit-down never assume execution at the reference.

Do not split an indivisible trading unit. One ordinary sellable lot of 100 shares cannot be planned as two 50-share sales in ordinary auction trading.

## 7. Dynamic protection

After a new high use the prewritten confirmation method to identify a higher valid pullback low before raising protection. Do not mechanically adopt every bar low, lower the reference to tolerate losses, permanently use initial invalidation for profit-taking or assume the old price was available after a gap.

Reassess actual post-gap structure. Distinguish a touch, sustained loss and failed reclaim. The first break in a sharp decline may warn immediately. Alert on the first breach of confirmed protection without waiting for another bar. Two short bars are an unvalidated noise filter and may never delay this warning. Do not suppress material risk for another confirmation. Alerts do not execute trades.

The reference signals structural risk. One need not wait for it to consider exit and fills are uncertain. Without a confirmed higher valid low include **cannot raise the protective reference yet** (尚不可上移保护参考). Append old and new values, evidence time and grounds without rewriting previous findings. See the [skill](../skills/liquidity-repair/SKILL.md) for closing bars, shadows and volume averages.

## 8. Records, communication and review

### 8.1 State and alerts

Save plan version, source, quote time, confirmed structure, candidate and confirmed protection, latest alert and evidence. Use only initial baseline, structure intact, weakening support, structure broken or insufficient data. Insufficient data still requires **check incomplete** and affected judgments. Never imply risk has cleared.

Alert on material changes only. Suppress duplicates. Reset intraday data on a new trading day while retaining necessary plan and alert history.

Define horizon, sessions, lunch, non-trading days and end conditions in advance. Apply the afternoon check in section 2. No indefinite monitoring or scheduled task is created here. For separately arranged checks the record keeper writes start and end times. Sampling and delays preclude real-time hard stops. Preserve existing schedules and snapshots, appending only user-approved changes to the window.

### 8.2 Conclusions

Use plain language matching the user (plain Chinese for Chinese requests). State cutoff, observations, implications for the original thesis and next condition. Prefer full judgments such as “structure still supports continued observation” (结构尚可，可继续观察) over color codes. Give data, structure and execution separate lines in the [record](trade-record.md). Never pass a new purchase across a blocking gap.

Separate facts, explanations and unvalidated parameters. Do not present stale quotes as current advice.

### 8.3 Review

After closure append actual fills, all costs including slippage, taxes, fees and financing, maximum favorable and adverse excursions, exit reason, deviations, missed trigger prices and failed fills. Use the [review card](templates/review.md).

Record process failures such as missing a noon release or prematurely dropping an effective date. Never use subsequent prices to rewrite the agreed exit. Version any rule change separately and retain prior text.

Discuss statistical edge only after freezing rules in advance and testing multiple events and securities out of sample with costs and failed fills.

## 9. Unvalidated parameters

The following manual examples and alert conventions have not passed those tests. None constitutes a universal rule or automatic execution default.

- Two completed five-minute bars for tentative stabilization, failed reclaim or duplicate suppression. Never delay the first protection warning.
- Fixed multiples or amounts for extreme volume, long lower shadows, large net buying or repayment.
- Fixed percentage stops, holding days or staged prices.
- Fixed 15- or 30-minute shock absorption periods.
- Fixed 2R or 3R targets or any universal price.
- Five-minute polling or a mandatory pullback after breakout.
- Profit or loss on any closed trade.
- External trading rules discussed in section 10.
- Case-specific zones and protection, including the [300308 record](cases/300308-2026-11.md).

## 10. External research

Public short-term material reviewed during drafting was never adopted. Links and trade conditions are deliberately omitted to avoid implying endorsement. No additional third-party rules, indicators or cases were introduced here.
