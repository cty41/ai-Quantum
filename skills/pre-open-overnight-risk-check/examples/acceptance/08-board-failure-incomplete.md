---
case_id: 08-board-failure-incomplete
title: 合成示例：必试官方公告栏取数失败时结论为检查不完整
synthetic: true
real_quotes: false
real_news: false
expects_status: 检查不完整
must_contain:
  - 合成
  - 检查不完整
  - 未取到
must_not_contain:
  - 未见风险
  - 没有这件事
  - 结论：无风险
  - 结论：无重大新闻
  - 文号
---

# Synthetic example 08 — Required notice boards unavailable

All times, quotes, people, rules, sources and events here are fictional (合成). This example is neither market data nor news.

- Skill: `pre-open-overnight-risk-check`
- Record version: synthetic-08
- Original hypothesis: Watch liquidity repair.
- Display zone: Asia/Shanghai
- Caller cutoff: D 09:10 Asia/Shanghai
- Actual delivery: D 09:10 Asia/Shanghai
- Watchlist: local subject A, overseas reference B
- Conclusion: check incomplete (检查不完整)

## Required coverage audit

| Channel | Result | Source and time | Notes |
| --- | --- | --- | --- |
| Shanghai exchange notices | Obtained | https://example.invalid/synthetic/sse-ok-8 D 08:40 Asia/Shanghai | No new rule within the window |
| Shenzhen exchange notices | Unavailable (未取到) | https://example.invalid/synthetic/szse-fail-8 D 08:41 Asia/Shanghai | Direct page failed |
| Beijing exchange notices | Unavailable (未取到) | https://example.invalid/synthetic/bse-fail-8 D 08:42 Asia/Shanghai | Always required. Direct page failed |
| CSRC notices | Obtained | https://example.invalid/synthetic/csrc-ok-8 D 08:43 Asia/Shanghai | No new rule within the window |
| Subject and selected peers' disclosures, suspensions, resumptions and investor relations | Obtained | https://example.invalid/synthetic/ir-8 | No suspension or resumption |
| Designated overseas regular close | Obtained | Authorized provider | 101 versus prior close 100 |
| Published after-hours price | Obtained | Same provider | 102 versus same day's regular close |
| Independent discovery source (财联社 / 上证报 / 新华财经) | Obtained | https://example.invalid/synthetic/wire-8 | Cannot replace missing boards |
| Relevant public remarks | Obtained | https://example.invalid/synthetic/speech-none-8 | No remarks in window |

Shenzhen and Beijing boards were unavailable. One alternative was attempted within the window. Retries stopped at cutoff.

## Facts (事实)

Report the regular close and after-hours price for B separately. They cannot replace unopened boards.

## Unverified leads (未核实线索)

None.

## Implications (含义)

Do not map available overseas prices to A-share opening moves. Missing boards prevent a conclusion about formal rules published in the window.

## Gaps

Shenzhen and Beijing exchange notice boards failed. Trading and margin financing or securities lending rules and other formal rules appearing only on these boards cannot be assessed.

Overall conclusion: **check incomplete** (检查不完整). Never infer safety or absence of an event from a page failure.
