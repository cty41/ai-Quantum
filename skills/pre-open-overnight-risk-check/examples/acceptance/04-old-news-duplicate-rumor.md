---
case_id: 04-old-news-duplicate-rumor
title: 合成示例：旧闻、转载合并与未核实传闻
synthetic: true
real_quotes: false
real_news: false
expects_status: 完整
must_contain:
  - 合成
  - 旧闻剔除
  - 转载合并
  - 线索待核实
  - 事实
  - 未核实线索
  - 含义
  - 不能证明
must_not_contain:
  - 结论：无风险
  - 结论：无重大新闻
---

# Synthetic example 04 — Old news, duplicates and rumors

All times, quotes, people, rules, sources and events here are fictional (合成). This example is neither market data nor news.

- Skill: `pre-open-overnight-risk-check`
- Record version: synthetic-04
- Original hypothesis: Watch liquidity repair and check for sudden material adverse events in the window.
- Display zone: Asia/Shanghai
- Caller cutoff: D 09:10 Asia/Shanghai
- Actual delivery: D 09:02 Asia/Shanghai
- Holding window: D-2 through D
- Watchlist: company A
- Nominal start: D 08:30 Asia/Shanghai
- Conclusion: complete (完整)

## Calendar and last completed overseas session

- Direct calendar opened. Local market open on D.
- Last completed overseas regular session D-1, no holiday.
- America/New_York standard time. The 16:00 close corresponds to D 05:00 Asia/Shanghai.

## Quotes

| Name | Session | Basis | Original time and zone | Asia/Shanghai | Value | Source | Direct or authorized | Retrieved at | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A's overseas related security | Regular close | Prior completed regular close 50 | D-1 16:00 America/New_York | D 05:00 | 47 | Direct quote page | Yes | D 08:45 Asia/Shanghai | A decline alone is no news event |

Direct pages also showed 46.5 after hours against the same day's regular close and 46 for the futures contract against prior settlement. Keep sessions separate and do not project the local open.

## News and leads

| Key | Event | First public | Updated | Retrieved | Cutoff | Delivered | Original link | Independent sources | Treatment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| synthetic-old-1 | D-14 | D-14 09:00 America/New_York | None. Morning reprint retains first publication | D 08:47 Asia/Shanghai | D 09:10 Asia/Shanghai | D 09:02 Asia/Shanghai | https://example.invalid/synthetic/old-release | 1 | Old news excluded (旧闻剔除) |
| synthetic-wire-1 | Unstated | D-1 15:00 America/New_York (D 04:00 Asia/Shanghai) | None | D 08:49 Asia/Shanghai | D 09:10 Asia/Shanghai | D 09:02 Asia/Shanghai | https://example.invalid/synthetic/wire-original | 1 | Reposts merged (转载合并) |
| synthetic-social-1 | Unstated | Post dated D 08:20 Asia/Shanghai | None | D 08:52 Asia/Shanghai | D 09:10 Asia/Shanghai | D 09:02 Asia/Shanghai | https://example.invalid/synthetic/social-post | 0 | Unverified lead (线索待核实) |

The two copies of `synthetic-wire-1` at `https://example.invalid/synthetic/wire-copy-a` and `https://example.invalid/synthetic/wire-copy-b` count as one original source. Exclude post-cutoff additions.

## Facts (事实)

1. The older release predated the window. Exclude this morning's reprint as old news.
2. The original wire page opened before cutoff. Its two copies add no independent sources. This routine market roundup contains no issuer announcement of sudden major adverse news.
3. The direct quote page shows a move from 50 to 47 against the prior completed regular close.

Within the opened issuer newsroom, original wire and direct quote page as of D 09:10 Asia/Shanghai, no material adverse item requiring inclusion was observed.

## Unverified leads (未核实线索)

A social post alleges an adverse event involving fictional person P. It lacks original documentation and independent reporting. The decline from 50 to 47 cannot prove (不能证明) the allegation or verify an event involving P or company A.

## Implications (含义)

The hypothesis gains no new adverse fact. Keep the post as a lead until a later check opens an original source. Never backfill later findings into this record. Do not map the decline to company A's local opening move.

## Independent price observations

- Selling pressure: not assessed
- Peer agreement: not assessed
- Price support: not assessed

News cannot fill these fields.

## Gaps

No core gaps. Resolved duplicates and old news do not count as gaps.

## Deduplication and evidence index

| Key or quote | Address | Retrieved at | Outcome |
| --- | --- | --- | --- |
| synthetic-old-1 | https://example.invalid/synthetic/old-release | D 08:47 Asia/Shanghai | Opened, predates window |
| synthetic-old-1 reprint | https://example.invalid/synthetic/old-reprint | D 08:48 Asia/Shanghai | Opened, no new fact |
| synthetic-wire-1 | https://example.invalid/synthetic/wire-original | D 08:49 Asia/Shanghai | Original opened |
| synthetic-wire-1 reprint | https://example.invalid/synthetic/wire-copy-a | D 08:49 Asia/Shanghai | Same wire |
| synthetic-wire-1 reprint | https://example.invalid/synthetic/wire-copy-b | D 08:50 Asia/Shanghai | Same wire |
| synthetic-social-1 | https://example.invalid/synthetic/social-post | D 08:52 Asia/Shanghai | Opened, unverified |
| Quote | https://example.invalid/synthetic/quote-direct | D 08:45 Asia/Shanghai | Direct page opened |

## Wording check

- Avoided claims of safety: yes
- Backfilled post-cutoff information: no
- Orders or sizing: no
- Adverse-news statement limited to checked sources and cutoff: yes
