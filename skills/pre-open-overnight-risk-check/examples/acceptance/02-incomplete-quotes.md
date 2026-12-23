---
case_id: 02-incomplete-quotes
title: 合成示例：行情过期或缺失，结论为检查不完整
synthetic: true
real_quotes: false
real_news: false
expects_status: 检查不完整
must_contain:
  - 合成
  - 检查不完整
  - 事实
  - 未核实线索
  - 含义
  - 停止重试
must_not_contain:
  - 结论：无风险
  - 结论：无重大新闻
---

# Synthetic example 02 — Stale or missing quotes

All times, quotes, people, rules, sources and events here are fictional (合成). This example is neither market data nor news.

- Skill: `pre-open-overnight-risk-check`
- Record version: synthetic-02
- Original hypothesis: Watch whether liquidity repair continues.
- Display zone: Asia/Shanghai
- Caller cutoff: D 09:10 Asia/Shanghai
- Actual delivery: D 09:10 Asia/Shanghai
- Holding window: synthetic window
- Watchlist: subject A
- Nominal start: D 08:30 Asia/Shanghai
- Conclusion: check incomplete (检查不完整)

## Calendar and last completed overseas session

- Local market open per `https://example.invalid/synthetic/cn-calendar-open`, opened D 08:41 Asia/Shanghai.
- Required overseas regular session: D-1.
- Use America/New_York. No direct quote was obtained for the session, so its page timestamp at the close cannot be confirmed.

## Quotes

| Name | Session | Basis | Original time and zone | Asia/Shanghai | Value | Source | Direct or authorized | Retrieved at | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A's overseas reference | Regular close | Unknown | Snippet dated D-8 | No verifiable zone | Snippet value 88 | Search snippet | No | D 08:50 Asia/Shanghai | Stale and indirect |
| A's overseas reference | After hours | Missing | | | | Candidate direct page | No | D 08:55 Asia/Shanghai | Page failed |
| A's overseas reference | Futures | Missing | | | | Next candidate in window | No | D 09:05 Asia/Shanghai | Cache only |

No authorized feed. One fallback within the window still yielded no direct page for the completed session. At 09:10 stop retries (停止重试) and deliver the gaps. Reject the snippet value 88.

## News and leads

| Key | Event | First public | Updated | Retrieved | Cutoff | Delivered | Original link | Independent sources | Treatment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | D 09:10 Asia/Shanghai | D 09:10 Asia/Shanghai | | | Gap |

No direct news page opened. Quote failures cannot establish an absence of news.

## Facts (事实)

The opened local calendar showed D as a trading day. No direct page or authorized source was available for the overseas regular close, after hours or futures.

## Unverified leads (未核实线索)

The snippet only showed that an old date appeared in search results. It provides no lead about a company or person.

## Implications (含义)

The overnight check neither supports nor falsifies the hypothesis. Missing quotes cannot establish opening direction.

## Independent price observations

- Selling pressure: not assessed
- Peer agreement: not assessed
- Price support: not assessed

News cannot fill these fields.

## Gaps

- Regular close available only as a stale snippet.
- After-hours direct page failed.
- Futures fallback still cached.
- Direct news page unopened.

Missing and stale core data require **check incomplete** (检查不完整).

## Deduplication and evidence index

| Key or quote | Address | Retrieved at | Outcome |
| --- | --- | --- | --- |
| Regular close | Search snippet without direct URL | D 08:50 Asia/Shanghai | Snippet only |
| After hours | https://example.invalid/synthetic/afterhours-fail | D 08:55 Asia/Shanghai | Failed |
| Futures fallback | https://example.invalid/synthetic/futures-cache | D 09:05 Asia/Shanghai | Cache only |

## Wording check

- Avoided claims of safety: yes
- Backfilled post-cutoff information: no
- Orders or sizing: no
- No statement about absence of major adverse news because core coverage failed.
