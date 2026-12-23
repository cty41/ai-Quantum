---
case_id: 01-complete-run
title: 合成示例：核心数据齐备
synthetic: true
real_quotes: false
real_news: false
expects_status: 完整
must_contain:
  - 合成
  - 事实
  - 未核实线索
  - 含义
  - 在已打开的来源内
must_not_contain:
  - 结论：无风险
  - 结论：无重大新闻
---

# Synthetic example 01 — Complete core data

All times, quotes, people, rules, sources and events here are fictional (合成). This example is neither market data nor news.

- Skill: `pre-open-overnight-risk-check`
- Record version: synthetic-01
- Original hypothesis: Keep watching the local subject for liquidity repair.
- Display zone: Asia/Shanghai
- Caller cutoff: D 09:10 Asia/Shanghai
- Actual delivery: D 09:05 Asia/Shanghai
- Holding window: several days to weeks in this example
- Watchlist: local subject A, overseas reference B
- Nominal start: D 08:30 Asia/Shanghai. Delivery followed this time. Do not mark completion at 08:30.
- Conclusion: complete (完整)

## Calendar and last completed overseas session

- Local market open per `https://example.invalid/synthetic/cn-calendar-open`, retrieved D 08:40 Asia/Shanghai.
- Overseas regular session D-1 ended with no intervening holiday.
- Standard time in America/New_York (UTC−5). The 16:00 close corresponds to D 05:00 Asia/Shanghai.

## Quotes

| Name | Session | Basis | Original time and zone | Asia/Shanghai | Value | Source | Direct or authorized | Retrieved at | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | Regular close | Prior completed regular close 100 | D-1 16:00 America/New_York | D 05:00 | 101 | Licensed provider | Yes, opened | D 08:42 Asia/Shanghai | Synthetic price |
| B | After hours | Same-day regular close 101 | D-1 18:00 America/New_York | D 07:00 | 102 | Licensed provider | Yes, opened | D 08:42 Asia/Shanghai | Separate from close |
| B | Futures | Contract F prior settlement 100 | D-1 19:00 America/New_York (standard) | D 08:00 | 103 | Licensed provider | Yes | D 08:44 Asia/Shanghai | Separate from after-hours stock price |

New York trails Shanghai by 13 hours in standard time, so D-1 19:00 corresponds to D 08:00. No conflicting values, search snippets or caches.

## News and leads

| Key | Event | First public | Updated | Retrieved | Cutoff | Delivered | Original link | Independent sources | Treatment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| synthetic-ir-none-1 | Exact time unspecified | D-1 12:00 America/New_York (D 01:00 Asia/Shanghai) | None | D 08:46 Asia/Shanghai | D 09:10 Asia/Shanghai | D 09:05 Asia/Shanghai | https://example.invalid/synthetic/ir-none-1 | 1 | Fact |

## Facts (事实)

The issuer's direct newsroom page contained a routine update without a sudden major adverse event in the holding window. First publication and access both preceded cutoff.

Within the sources opened (在已打开的来源内), as of D 09:10 Asia/Shanghai, no material adverse item requiring inclusion in this window was observed.

## Unverified leads (未核实线索)

None.

## Implications (含义)

The hypothesis remains under observation. News offers no new price confirmation. Keep B's regular close, after-hours and futures separate. Do not map them to a local opening move.

## Independent price observations

- Selling pressure: not assessed
- Peer agreement: not assessed
- Price support: not assessed

News cannot fill these fields.

## Gaps

No core gaps.

## Deduplication and evidence index

| Key or quote | Address | Retrieved at | Outcome |
| --- | --- | --- | --- |
| B quotes | Authorized source without public URL | D 08:42 Asia/Shanghai | Opened |
| synthetic-ir-none-1 | https://example.invalid/synthetic/ir-none-1 | D 08:46 Asia/Shanghai | Direct page opened |

## Wording check

- Avoided claims of safety: yes
- Backfilled post-cutoff information: no
- Orders or sizing: no
- Adverse-news statement limited to checked sources and cutoff: yes
