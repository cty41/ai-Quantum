# Pre-open overnight risk record

Use with [the skill](SKILL.md) and [evidence contract](../../docs/evidence-contract.md). Remove instructional text in parentheses from the final record. Keep private positions, fills, accounts, keys, delivery addresses and local paths out. For Chinese requests use the Chinese labels below and write the body in Chinese.

- Maximum data age supplied by caller (数据最长龄期): unspecified / value for this run. If unspecified, exceeded, missing, conflicting or on an unresolved basis, do not confirm the affected quote. Include **check incomplete** (检查不完整) in the overall conclusion and list affected judgments. Never imply safety.
- Skill (技能): `pre-open-overnight-risk-check`
- Record version (记录版本):
- Holding window (持有窗口):
- Original trading hypothesis (原交易假设):
- Watchlist (当次观察名单):
- Display time zone (显示对照): Asia/Shanghai
- Caller cutoff (调用方截止时间, original zone / Asia/Shanghai):
- Actual delivery (实际交付时间, original zone / Asia/Shanghai):
- Nominal start (名义开始时间, if supplied, no proof of completion):

## Shared fields (共享字段)

Match the [trade record](../../docs/trade-record.md). Write “not applicable” (不适用) where appropriate.

- Record ID (记录编号):
- Rule version (规则版本):
- Holding window (持有窗口):
- Price hypothesis (价格假设):
- Evidence cutoff (证据截止, as of, original zone / Asia/Shanghai):
- Sellable quantity (当前可卖数量):
- Protective reference and rationale (保护参考及其依据): unset / current value. No fill guarantee or requirement to wait for that price before considering an exit.
- Open gaps (未关闭缺口): blocking / nonblocking

## Three questions (三个问题)

- Data: data are sufficient, fresh, and consistent in basis (数据：数据足够、仍新且口径一致) / check incomplete (检查不完整)
- Structure: structure still supports continued observation (结构：结构尚可，可继续观察) / structure has weakened (结构转弱) / structure has failed (结构破坏) / structure not assessed this check (本次未评估结构) / cannot raise the protective reference yet (尚不可上移保护参考)
- Execution: the written plan is executable under current rules (执行：按现行规则可以执行所写计划) / plan not executable under current rules (计划按现行规则不可执行) / check incomplete (检查不完整)
- Overall conclusion (总结论):

Older synthetic examples use “complete” (完整) for sufficient, fresh and consistent core data alone. This grants no clearance for action or new entry. Missing, stale, conflicting or unresolved evidence requires **check incomplete** (检查不完整) overall. Never claim “no risk” or “no material news.”

## External or overnight events (外部或隔夜事件观察)

Include only sources and times actually obtained. Otherwise write “not obtained this run” (本次没有取得). An overnight decline cannot establish that an earlier sale at the high was possible. Never infer that the holder must sell at the open. No news listener is provided.

- Source URL or official page ID (来源 URL 或官方页面标识):
- Retrieved at (检索时间):
- Data as of (数据 as-of 时间):
- Session (会话):
- Excerpt (摘录):
- Avoided inferring a sale at the high or compulsory sale at the open: yes / no such event

## Calendar and last completed overseas session (日历与上一完整海外时段)

- Local market open today and calendar source:
- Last completed overseas regular session, including shifts across holidays:
- Session time zone and daylight-saving status:
- Local holiday: record that there is no corresponding open. Do not infer an opening move from overseas prices.

## Quotes (行情)

Separate regular closes, after-hours prices and futures. Leave unavailable sessions blank and record the gap. Never substitute one session for another.

| Name | Session | Basis | Original time and zone | Asia/Shanghai | Value | Source | Direct page or authorized source | Retrieved at | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | | | |

For each quote also provide the following.

- Units (单位):
- Adjustment or corporate action basis (复权或公司行为口径): not applicable / specify. If blank, do not compare and mark **check incomplete** (检查不完整).
- Data as of (数据 as-of 时间):
- Excerpt or data sample (摘录或数据片段):
- Rule version (规则版本):

Conflicting values:

Stale, snippet-only or cached entries:

## Required coverage audit (必试渠道覆盖审计)

Mark each obtained / unavailable / downgraded (已取到 / 未取到 / 降级), source, retrieval time and failure reason. Any unavailable required channel forces **check incomplete** (检查不完整) overall. Still report what was obtained. Inaccessibility cannot establish absence or safety. Standing themes cover trading and margin rules, export controls and tariffs, and relevant officeholders' remarks. Generate other terms from the hypothesis. Index futures are optional.

| Channel | Result | Source and time | Notes |
| --- | --- | --- | --- |
| Shanghai exchange notices (上交所) | | | |
| Shenzhen exchange notices (深交所) | | | |
| Beijing exchange notices (北交所) | | | Attempt every time |
| CSRC notices (证监会) | | | |
| Subject and selected peers' disclosures, suspensions, resumptions and investor relations | | | |
| Designated overseas companies' regular closes | | | Separate from after hours |
| Their published after-hours prices | | | State basis |
| At least one independent newswire (财联社 / 上证报 / 新华财经) | | | Reposts cannot corroborate |
| Public remarks relevant to current roles and events | | | Prefer official releases or full transcripts |

## Channels of impact (影响链)

For each channel choose strengthening / weakening / neutral / not assessed this run (加强 / 削弱 / 中性 / 本次未评估).

- Current observation hypothesis (当期观察假设):
- Selling pressure (卖压):
- Funding conditions (资金条件):
- Industry demand (行业需求):
- Material risk (重大风险):

Include favorable official rules and identify affected channels. Softer rhetoric does not repeal a rule. Endorsement does not reinstate an individual.

## News and leads (新闻与线索)

| Deduplication key | Event time (事件发生时间) | First public | Updated | Retrieved at | Cutoff | Delivered | Original link | Number of independent sources (独立来源数) | Treatment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | | | |

Use only fact (列入事实), old news excluded (旧闻剔除), reposts merged (转载合并), unverified lead (线索待核实) or gap (缺口). Preserve pending effective dates below even for excluded news already traded.

## Announced measures pending effectiveness (观察日历上尚未生效的已公布安排)

Write “none” (无) if empty. A prior market reaction removes only the fresh-shock classification. Keep the measure on the calendar until effective or the position is flat. In watch-only cases, keep pending measures through the observation window. Flag the last trading day before effectiveness. This cannot authorize buying or continuing to hold. Today's midday releases fall outside this pre-open check.

| Measure | First public | Effective date | Current implications for funding or advance positioning, separate from new shocks | Original |
| --- | --- | --- | --- | --- |
| | | | | |

For all times retain the original zone and give Asia/Shanghai alongside in a note, column or extra line.

## Facts (事实)

Include only facts verifiable from sources opened this run.

## Unverified leads (未核实线索)

Put social posts, unilateral claims and reprints lacking the original here. A falling price cannot prove an event involving a particular company or person.

## Implications (含义)

Report strengthening, weakening or neutral impact on the hypothesis or channels. No orders, sizing, probabilities or mechanical mapping to the A-share open. For remarks record first public time, wording and context. Distinguish quotations, interpretation, effective rules and pricing inferences.

## Relationship to selling pressure, peers and price support (与卖压、同业和承接的关系)

News cannot substitute for independent price observations. If absent, write “not assessed this run” (本次未评估).

- Selling pressure (卖压):
- Peer agreement (同业是否一致):
- Price support (价格承接):

## Gaps (缺口)

List each gap and affected judgment. Missing, stale or conflicting core data or an unresolved required basis require **check incomplete** (检查不完整) overall. Never imply risk has been ruled out.

## Deduplication and evidence index (去重与证据索引)

Use one outward-facing key per event. Preserve retrieval history below without personal data.

| Key or quote | URL | Retrieved at | Access result |
| --- | --- | --- | --- |
| | | | |

## Wording check (用词核对)

- Avoided “no risk” and “no risk observed”?
- Limited any statement of no verifiable change to the hypothesis or four channels to the checked sources and cutoff?
- Recorded obtained, unavailable or downgraded for every required channel?
- Backfilled post-cutoff information or counted it as a miss?
- Included orders or position sizing?
