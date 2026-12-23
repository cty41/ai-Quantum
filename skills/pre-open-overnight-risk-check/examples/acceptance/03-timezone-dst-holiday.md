---
case_id: 03-timezone-dst-holiday
title: 合成示例：时区、夏令时与假日
synthetic: true
real_quotes: false
real_news: false
expects_status: 完整
must_contain:
  - 合成
  - 夏令时
  - 上一完整
  - 休市
  - 事实
  - 未核实线索
  - 含义
must_not_contain:
  - 结论：无风险
  - 结论：无重大新闻
---

# Synthetic example 03 — Time zones, daylight saving and holidays

All times, quotes, people, rules, sources and events here are fictional (合成). This example is neither market data nor news.

- Skill: `pre-open-overnight-risk-check`
- Record version: synthetic-03
- Original hypothesis: Produce pre-open records only on local trading days.
- Display zone: Asia/Shanghai
- Caller cutoff: H 08:50 Asia/Shanghai (09:10 on trading days)
- Actual delivery: H 08:48 Asia/Shanghai
- Holding window: synthetic window
- Watchlist: overseas reference B
- Nominal start: 08:30 on weekdays is illustrative. H is a weekday and a local holiday. The caller supplied a special cutoff for H.
- Conclusion: complete (完整)

## Calendar and last completed overseas session

- Local market closed (休市) on H per exchange calendar `https://example.invalid/synthetic/cn-calendar-closed`. A weekday alone cannot establish trading.
- Overseas Friday is a holiday. The last completed (上一完整) regular session is Thursday. Never label Thursday's close as Friday's.
- Assume Thursday falls in daylight saving time (夏令时) in America/New_York, UTC−4. The following are time conversions only.
  - Daylight saving: Thursday 16:00 America/New_York = Friday 04:00 Asia/Shanghai.
  - Standard time: Thursday 16:00 America/New_York = Friday 05:00 Asia/Shanghai.
- This case uses daylight saving. Friday 05:00 would be invalid here.
- No local A-share opening on H. Do not draw an opening conclusion from Thursday's overseas close.

## Quotes

| Name | Session | Basis | Original time and zone | Asia/Shanghai | Value | Source | Direct or authorized | Retrieved at | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | Regular session boundary | Thursday was the last completed session | Thursday 16:00 America/New_York, daylight saving | Friday 04:00 | No price | Calendar | Direct calendar opened | H 08:40 Asia/Shanghai | Time only |

This calendar exercise supplies no prices. Never invent a holiday close. Leave after-hours and futures blank for a closed local market without an opening assessment. If requested, record prices separately once direct pages are available. Missing prices are not zero.

## News and leads

| Key | Event | First public | Updated | Retrieved | Cutoff | Delivered | Original link | Independent sources | Treatment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| synthetic-calendar-only | Local closure H | Published calendar closure | None | H 08:40 Asia/Shanghai | H 08:50 Asia/Shanghai | H 08:48 Asia/Shanghai | https://example.invalid/synthetic/cn-calendar-closed | 1 | Fact |

Without a local open, no overnight news task applies. Do not invent news.

## Facts (事实)

The direct local calendar confirms closure on H. Friday's overseas holiday leaves Thursday's daylight-saving close as the last completed regular close. The nominal 08:30 start creates no opening record.

## Unverified leads (未核实线索)

None.

## Implications (含义)

The pre-open hypothesis does not apply on H. Wait for a local trading day and recheck whether US Eastern time then observes daylight saving.

## Independent price observations

- Selling pressure: not assessed
- Peer agreement: not assessed
- Price support: not assessed

News cannot fill these fields.

Closure cannot confirm these judgments.

## Gaps

Prices are outside this case's requirements. Their absence is no core conflict. A session boundary cannot serve as a trade price.

## Deduplication and evidence index

| Key or quote | Address | Retrieved at | Outcome |
| --- | --- | --- | --- |
| synthetic-calendar-only | https://example.invalid/synthetic/cn-calendar-closed | H 08:40 Asia/Shanghai | Direct page opened |

## Wording check

- Avoided claims of safety: yes
- Backfilled post-cutoff information: no
- Orders or sizing: no
- No statement about absence of major adverse news. The calendar establishes closure only.
