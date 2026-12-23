---
name: pre-open-overnight-risk-check
description: "Check overnight risk, official notices, news and market sessions before the local open (盘前隔夜风险检查、盘前新闻、开盘前检查、隔夜风险、公告核查). Select A shares or Hong Kong separately. For A-share liquidity repair over several days to weeks, verify the calendar and last completed overseas session. Timestamp regular closes, after-hours trades and futures separately. News supplements selling pressure, peer agreement and price support. Keep announced rules until effective or the position is flat (until the observation window ends for watch-only cases), even if already traded. Midday releases need separate coverage. For missing, stale, conflicting or unresolved core evidence, say check incomplete (检查不完整), identify affected judgments and never claim safety. Requires a complete clone. No feed, scheduler or orders."
---

# Pre-open overnight risk check

Use `pre-open-overnight-risk-check` manually or with an agent. Answer in the user's language unless asked otherwise. 中文提问默认用中文，沿用中文字段和结论，保留原始引文。Use **complete** (完整) or **check incomplete** (检查不完整) for coverage. Preserve the source language of quotations and label any translations.

For an A-share liquidity-repair hypothesis over several trading days to several weeks, check the calendar, the last completed overseas session and developments available before the local open. Use the hypothesis and four channels of impact below to identify information that might change the morning assessment. Include relevant favorable official notices even if they would fail a screen for sudden major bad news. Overseas moves serve only as explicit external reference points. Do not import other markets' trading frameworks.

This procedure has no live news or price integration, paid connection or scheduler. The caller supplies a nominal start. Never guarantee delivery at that time or discovery ahead of others. Do not place orders, predict black swans or aim for or claim a sale at the high.

Follow the [price discipline](../../docs/strategy.md). News only supplements fading selling pressure, peer agreement and price support. It cannot replace those checks or change agreed rules for holding, adding or exiting. Run this check first, then use [liquidity repair](../liquidity-repair/SKILL.md) for same-day structure, closing volume and financing. This check does not automatically cover intraday or lunchtime announcements. For positions held through lunch, liquidity repair requires a separate official-news check before afternoon trading. Do not create an intraday schedule.

This repository version dates from 2026-11-13. It could not have guided the sale reported on 2026-11-12. A private copy with the same name in the original environment is outside this clone and unaffected by edits here. See [maintenance](../../docs/maintenance.md). Keep analysis separate from data adapters. None are included.

Follow the [evidence contract](../../docs/evidence-contract.md). Append to the same [trade record](../../docs/trade-record.md). Answer data, structure and executability separately. Use only the caller's maximum data age for this run. There is no validated default in minutes. If age is unknown or excessive, core data are missing or conflicting, or a required comparison basis remains unresolved, treat the affected data as unavailable. The overall conclusion must include **check incomplete** (检查不完整) and list the affected judgments. Never imply that risk has been ruled out. Follow the [dialogue principles](../short-term-dialogue-principles/SKILL.md) for discussing evidence, hypotheses and decisions without changing the required sources or conclusion wording.

In **External or overnight events** record only sources and times actually obtained. An overnight decline proves neither that an earlier sale at the high was possible nor that a sale at the open is mandatory. This section adds no listener or separate skill. The first four [acceptance examples](examples/acceptance/01-complete-run.md) use coverage labels alone. Complete coverage grants no clearance. See the [three-question walkthroughs](../../docs/examples/synthetic/README.md).

For independently selected Hong Kong securities or morning and afternoon news checks, use [market-specific monitoring](../liquidity-repair/monitoring.md) for the local calendar, sources and cutoff. The A-share examples below apply to mainland observations. Assess news about a selected Hong Kong security for its impact on that security itself.

## Use in a complete clone

Read this directory in place. Links to `../../docs/` depend on that layout. Do not copy the folder into a private skills directory as an installation method. There is no installer. Cursor and other ordinary agents do not automatically install this skill from `skills/pre-open-overnight-risk-check/SKILL.md`. [llms.txt](../../llms.txt) is navigation only and grants no permissions or automatic loading.

Reading the skill creates no schedule. Private routines from the original environment are absent from this clone. Do not modify them when reading or updating this skill. Keep run-specific inputs out of general rules. See the [public example configuration](examples/config.example.yaml).

## Collect the required inputs

For each missing item, record a gap without inventing a value. Include **check incomplete** (检查不完整) in the overall conclusion, name affected judgments and never imply safety.

- Watchlist with security, market and role for each entry (subject, external reference or peer).
- The specific holding window within several trading days to several weeks.
- The original trading hypothesis against which news will be assessed.
- Delivery cutoff with time zone.
- Evidence location and recipients supplied for this run only. Keep private identities, positions, fills, keys and local paths out of the record.

For foreign securities in an A-share check, specify reference or peer before checking the exchange calendar. Never mechanically convert a foreign return to an A-share opening move.

## 1. Verify calendars and the last completed overseas session

Use official exchange or regulator schedules for the local and relevant overseas markets. Check holidays and exceptional closures. A weekday need not be a trading day.

Find the **last completed regular session** overseas. Look further back across exchange holidays. Apply the market's local daylight-saving rules, e.g. `America/New_York` for US Eastern time. Do not assume a constant UTC offset.

If the local market is closed, report that there is no corresponding open today. Do not turn overseas moves into forecasts for the next trading day.

Information first published after the cutoff is outside this run and does not count as a miss. Carry it to the next pre-open window and check whether the target market has already traded on it. Do not add weekend or intraday schedules.

The public A-share example uses Asia/Shanghai, with a nominal start of 08:30 on an exchange trading day and a target record before the 09:15 opening call auction. Verify holidays first. Even a separate routine scheduled for 08:15–08:30 may queue. No output at 08:30 is guaranteed.

## 2. Separate sessions, timestamps and comparison bases

Give each price its own row. Never combine the following as a single overnight change.

| Session | Comparison basis |
| --- | --- |
| Regular close | Last completed regular close against the preceding completed regular close in that market |
| After hours | Same trading day's regular close. Flag sparse trading and record a gap when no trades occurred |
| Futures | Identify the contract and its own reference, e.g. prior settlement. Never use futures as an after-hours stock quote |

Retain each original timestamp and time zone alongside Asia/Shanghai. Do the same for retrieval time, cutoff and actual delivery. Use completed sessions for confirmation. An unfinished price can only serve as an alert, never as a confirmed close.

## 3. Verify quotes

Prefer a licensed source the caller is authorized to use and can actually open this time. Record its name and retrieval time. Never assume access. Otherwise use verifiable public pages.

1. Search only to locate candidate URLs.
2. Open the direct quote or article page. Read the price, session and time on the page.
3. Record retrieval time, final URL, success or failure and whether the full page or only a summary was visible.

Search snippets, titles and caches cannot establish a current price. Record a gap for an inaccessible direct page. Never invent an access result. Documentation cannot serve as an access log.

The [source guide](sources.md) distinguishes exchanges, third parties and terminals. It lists candidates only. Use paid terminals only with legitimate access. Never bypass paywalls or share credentials.

## Collection principles

Apply all four principles together and maintain the effective-date calendar.

1. **Search broadly.** Check the list and market-wide official notices. Generate searches from the current hypothesis and three standing themes below. Go beyond ticker searches and give equal weight to confirming and contrary evidence.
2. **Screen by impact.** Evaluate the hypothesis and exactly four channels of impact — selling pressure, funding conditions, industry demand and material risk. Classify effects as strengthening, weakening or neutral. A speaker or news category alone does not qualify an item. Omit macro remarks without a relevant link.
3. **Check the original.** Verify wording, context and first public time. Use media only to discover leads. Distinguish statements, formal rules and implementation. Softer rhetoric does not repeal a rule. An endorsement establishes neither reinstatement nor a change in governance.
4. **Document coverage.** Record successes and failures. An unsuccessful search cannot establish absence. Never describe an inaccessible page as “no risk observed” or “this did not happen.”

**Effective-date calendar.** Keep announced rules and policies on the calendar until they take effect or the position is flat. For watch-only cases without a position, track pending measures through the end of the observation window. If the market has already traded on an announcement, exclude it as a fresh shock but retain the date. Flag possible funding changes or advance positioning, including on the last trading day before effectiveness. Do not dismiss it as old news, authorize a purchase or continued holding from it, or cancel an exit already triggered.

Use only three standing themes for searches — market trading and margin financing/securities lending rules (市场交易与两融制度), export controls and tariffs (出口管制与关税), and public remarks by relevant officeholders (相关岗位公开发言). Generate other terms from the current hypothesis. Update roles by event, without a celebrity roster. The caller supplies the watchlist. Never hard-code securities, prices or sizes in the general skill.

### Required coverage audit

Attempt every channel on each run. In the [output template](output-template.md) mark each obtained, unavailable or downgraded (已取到 / 未取到 / 降级). Use this list to audit coverage, independently of impact screening.

- Notice boards of the Shanghai, Shenzhen and Beijing exchanges and the China Securities Regulatory Commission during the lookback window. Always attempt Beijing.
- Announcements, suspensions and resumptions, and investor relations for each subject and caller-selected peer.
- Prior trading day's regular close and published after-hours prices for designated core overseas companies in separate rows.
- At least one independent newswire (财联社, 上证报 or 新华财经). Syndication does not provide independent verification. Return to official originals for important conclusions.
- Public remarks relevant to the current roles and event. Prefer official releases, full interviews and press conference transcripts.

A major overseas story never ends the search. Include favorable official changes such as margin rules and assess their effect. Index futures are optional. Include them only with a reliable quote, contract, timestamp and basis. Missing futures alone do not make coverage incomplete. If any required channel is unavailable, mark the entire check **check incomplete** (检查不完整) and still report verified findings.

Keep the user brief short. Put detailed coverage in the template. Do not trade or modify private routines.

## 4. News and leads

Check issuer relations pages or newsrooms, original exchange and regulatory releases and traceable mainstream reports. Include items that could affect the hypothesis or morning assessment through a channel above, including favorable notices. Never turn long-term earnings projections or supply narratives into opening conditions.

For each item record event time (use “not stated on page” if absent), first publication, article update, retrieval, caller cutoff and actual delivery separately. Keep original zones and Asia/Shanghai equivalents.

Use first publication even for a morning reprint. Exclude pre-window releases from new overnight events. The evidence log may note the excluded reprint. Exclude events already traded as fresh shocks. Preserve pending dates in the archive. Apply the effective-date calendar above, including the last trading day before effectiveness.

Keep social posts as unverified leads. Two copies of one wire, notice or press release count once. Independence requires another original document or separately sourced original reporting. Attach original links and list missing links, inaccessible pages and inconsistent times as gaps.

A price drop cannot prove bad news about a particular company or person. Require a verifiable original before attributing an event. Do not backfill information first available after cutoff or count it as a miss.

For remarks, preserve exact words, context and first public time. Label direct quotation, interpretation, effective rule and pricing inference separately. When the original is unavailable, state evidence quality and downgrade it.

## 5. Materiality and conclusions

Explain the lookback window, access to an original or traceable source and the effect on the current hypothesis or a named channel. Justify materiality. Never present arbitrary price thresholds as backtested. Avoid untested thresholds, probabilities, sizing and trade instructions. News cannot authorize entry.

Separate facts, unverified leads and implications into three sections. Limit implications to strengthening, weakening or neutral effects. Use only these coverage conclusions.

- **Complete (完整).** All core items and required channels have direct pages or authorized sources, full timestamps and comparison bases, and explained conflicts. If nothing material was found, use “Within [sources checked and accessible this run], as of [cutoff], no verifiable item was found that would change the current hypothesis or any of the four channels of impact.” In Chinese use “在〔当次已查且能打开的来源〕内、截至〔截止时间〕，未见可核验的、会改变当期假设或四条影响链的事项。” Never extend that statement beyond those sources or that cutoff.
- **Check incomplete (检查不完整).** Apply when core quotes or calendars are missing, stale or conflicting, a required direct page did not open, a required channel is unavailable or a necessary basis remains unresolved. Include the literal **check incomplete** or **检查不完整** in the overall conclusion, name each affected judgment and report what was obtained. Never claim “no risk,” “no material news,” “no risk observed,” or that risk has been ruled out.

Do not infer safety in unchecked areas. Even complete news coverage only supplements the independent price and volume assessment of selling pressure, peer agreement and support under the [discipline](../../docs/strategy.md).

## 6. Delivery window

Try another candidate only within the caller's window. At cutoff deliver verified facts, unverified leads and all gaps, then stop. Log queue delays, page failures and conflicts in the same record. Do not defer delivery indefinitely for retries. Record nominal start and actual delivery separately even when late.

## 7. Deduplication and evidence

Use a stable key combining original ID (notice number, wire ID or canonical URL) and first publication time. Publish one merged item per event. Reposts add no new facts. The evidence index may keep the retrieval history with URLs, times and outcomes. Exclude identities, private positions, fills, accounts, keys, private delivery addresses and local paths.

## 8. Output

Complete the [single template](output-template.md). Keep the brief short and the full audit, downgrades and quotations in that record. Include pending effective dates and current implications in the brief even if the announcement is old. Where complete coverage produced no material findings, limit the statement to checked sources and cutoff. Do not claim safety or coverage of future midday releases.

All [acceptance examples](examples/acceptance/01-complete-run.md) are synthetic. Never cite them as market records. Cases 01–04 cover calendars, sessions, stale quotes and deduplication. Cases 05–08 cover continued official checks despite major overseas news, remarks versus repeal or reinstatement, post-cutoff information and a failed required notice board.

## Limits and future evaluation

No live push, exchange, Yahoo, wire or terminal connection is included. No scheduler, timing guarantee or priority over the market. Leave external routines untouched. Do not place or recommend specific trades, size positions, predict black swans, rule out unseen events, claim a sale at the high or present a check as a validated edge.

This process has not been validated. Future evaluation would require frozen rules, timestamped evidence available by each cutoff and out-of-sample tests across multiple events and securities. Account for T+1, slippage, taxes, fees and financing interest. Never revise earlier judgments using hindsight.
