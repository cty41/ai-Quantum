# Market-specific monitoring after research

Deliver findings first. Invite the user to follow remaining questions. Identify securities, markets, observation period and specific triggers, for example whether volume falls on a retest while peers hold VWAP. Offer the tasks below independently. Before afternoon trading, news coverage includes every selected security without requiring positions or account data.

| Optional task | When | What to establish |
| --- | --- | --- |
| Morning pre-open news | Work back from the venue's opening that day. Record the agreed cutoff. | Which announcements, policies or events since the previous coverage cutoff change the hypothesis? Verify sources and effective dates using the [pre-open check](../pre-open-overnight-risk-check/SKILL.md). |
| Intraday observation | Every ten minutes during the selected market's trading sessions | Do completed, time-aligned prices and volumes show a VWAP reclaim, a lighter-volume retest and improving peers? Has a flagged low just broken for the first time? Record approach, confirmation or invalidation. Log normal fluctuations and repeated states. |
| News before afternoon trading | Before reopening on days with afternoon trading | Check morning and midday releases. Record first publication time, original source, affected securities and specific observation conditions. Deduplicate against morning coverage. Keep the midday check for positions held over lunch. |

## Selection and registration

Offer all three in one message, for example “I can check overnight announcements before the open, review repair signals every ten minutes during trading and check midday news before the afternoon session. Which would you like, or should I enable all three?” Include current statuses in the same message when already configured. Act on choices already made.

When resuming, retain the previous selection. If only intraday monitoring is found, verify prior authorization for both news tasks. Register previously selected but omitted tasks and leave unclear choices pending selection. A request for one news scan authorizes that scan alone. Always report each of the three tasks as enabled, paused, unregistered or pending verification. Only a host scheduled-trigger record establishes the first automatic execution. With manual scans alone write “first automatic execution pending verification” (首次自动执行待核).

1. Identify each security by exchange and code. Selecting only a company's A share covers that security alone. Hong Kong stocks can form a separate group. If both listings are selected, keep quotes, VWAP, flagged lows, news cutoffs and closing records separate.
2. List selected tasks, observation period, news cutoff targets, time zones, sources and alert destination. Register after user selection, retaining specified choices. Use the day's published SSE, SZSE or HKEX calendar and applicable security sessions for the next trigger. Handle different holidays, lunch breaks, half days and temporary changes. Distinguish continuous trading from closing auctions. Archive closes only on actual closing evidence. Never join a ten-minute window across lunch. Skip afternoon tasks on half days and intraday wake-ups when closed.
3. Query registered tasks through the current host. Verify group, task type, session and status. Reuse matches. Leave paused tasks paused unless the user requests resumption. Recheck uncertain registration before retrying. Verify the host's calendar scheduling, data access and message destination capabilities. If only one-off checks are possible, identify available capabilities and unregistered tasks.
4. Report status, markets, securities and verified next run time with time zone for each task. Distinguish successful registration from successful first execution. Log scheduled time, actual retrieval time, quote session and result each round. Stop at the agreed end condition. This public procedure needs no host task identifiers.
5. For news alerts, report only new information affecting observation conditions or position risk. Keep pending effective dates. Record official sources actually checked, including Hong Kong issuer announcements, HKEX disclosures and applicable regulators. Consult courts or policy issuers when needed. For unverifiable key sources or quotes, report **check incomplete** (检查不完整) with affected judgments. Alert on collection or scheduling failures material to user reliance.

<a id="intraday-check"></a>

## Intraday check by security

When registering an intraday task, include instructions in the host's saved task to load and apply both [the skill](SKILL.md) and this section from the complete clone on each run. Proceed in order.

1. Derive the securities due this round from the selected list, market, trading day and session. Match market and code against the previous corresponding records. Recover valid flagged lows and signal states for each security.
2. After the market snapshot, retrieve each stock's intraday path, completed short-interval price and volume, evolving VWAP, time-aligned peers and applicable prior-day financing data. Apply existing conditions to assess reclaims, lighter-volume retests, higher lows, changes in relative performance and remaining room to nearby resistance. Independent quote evidence suffices to report a first break of a flagged low. With only a point quote, keep seeking required detail. If still unavailable, document the source gap and affected judgments.
3. Record one row per expected code in the [output template](output-template.md). Use “checked, no trigger” (已检查未触发) only with sufficient evidence. Mark missing conditions **check incomplete** and send other established alerts. Deduplicate by security, then count expected securities, available quotes, completed signal checks and remaining gaps. Proactively flag group-wide absence of verification as a collection or execution failure. Log ordinary fluctuations and repeat signals without alerting.

## Independent Hong Kong observation

Assess approach, confirmation and first invalidation independently for directly selected Hong Kong stocks. Verify local calendar, currency, turnover and share units, adjustment basis and time-aligned peers. Missing key stock quotes leave the signal pending. Use Hong Kong breadth, IV and financing-related data only after documenting and verifying each local source, timestamp, coverage, definition and comparability. List judgments affected by missing context and still report independently established stock alerts. Never fill Hong Kong fields using mainland ETF IV, Shanghai/Shenzhen breadth or A-share margin balances. Assess executability separately against the security's trading and settlement rules, trading unit, costs and actual user constraints. This observational extension requires independent validation.

## Synthetic acceptance cases

synthetic: true. These examples illustrate the process without real quotes.

- All three securities due have quotes and market context. The first intraday-detail request fails. On retry A has enough evidence to confirm a retest, B is fully checked without a trigger and C still has only a point quote. Record “3 due, 3 quoted, 2 verified”. Alert on A and mark C's retest check incomplete. If all three end with quotes only, list each gap and report failure of per-security verification this round.
- If only Vanke A (万科 A) and the intraday and pre-afternoon tasks are selected, register just those two tasks. Check existing registrations before handling a repeat request. If Vanke's Hong Kong listing is also selected, continue after the A-share close only while Hong Kong still trades. Record separate cutoffs for the two closing conclusions.
- For Longfor Group (龙湖集团) alone, use the Hong Kong calendar. On a verified first break of a flagged low, report invalidation that round. If Hong Kong IV history is insufficient, also report “check incomplete, Hong Kong IV historical percentile unknown” (检查不完整，港股 IV 历史分位未知). If the stock quote itself is stale, leave the break pending verification.
- If the host lacks persistent scheduling, report available one-off checks. Neither reading the skill nor finishing research resumes a paused monitor.
