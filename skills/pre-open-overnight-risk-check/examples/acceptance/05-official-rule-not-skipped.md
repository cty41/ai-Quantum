---
case_id: 05-official-rule-not-skipped
title: 合成示例：窗口内的交易所正式规则按影响链收入，不因一条海外新闻而跳过
synthetic: true
real_quotes: false
real_news: false
expects_status: 完整
must_contain:
  - 合成
  - 检查不完整
  - 加强
  - 资金条件
must_not_contain:
  - 结论：无风险
  - 未见风险
  - 文号
---

# Synthetic example 05 — An overseas story cannot displace official rule checks

All times, quotes, people, rules, sources and events here are fictional (合成). This example is neither market data nor news.

- Skill: `pre-open-overnight-risk-check`
- Record version: synthetic-05
- Original hypothesis: Observe liquidity repair in subject A assuming no further funding tightening.
- Display zone: Asia/Shanghai
- Caller cutoff: D 09:10 Asia/Shanghai
- Actual delivery: D 09:06 Asia/Shanghai
- Holding window: several days to weeks in this example
- Watchlist: local subject A, overseas reference B
- Lookback: D-1 local close to D 09:10 Asia/Shanghai
- Conclusion: complete (完整)

## Required coverage audit

| Channel | Result | Source and time | Notes |
| --- | --- | --- | --- |
| Shanghai exchange notices | Obtained | https://example.invalid/synthetic/sse-board D 08:41 Asia/Shanghai | One trading rule change |
| Shenzhen exchange notices | Obtained | https://example.invalid/synthetic/szse-board D 08:42 Asia/Shanghai | No new rule within the window |
| Beijing exchange notices | Obtained | https://example.invalid/synthetic/bse-board D 08:43 Asia/Shanghai | Always required. No new rule within the window |
| CSRC notices | Obtained | https://example.invalid/synthetic/csrc-board D 08:44 Asia/Shanghai | No new rule within the window |
| Subject and selected peers' disclosures, suspensions, resumptions and investor relations | Obtained | https://example.invalid/synthetic/ir-none-5 D 08:46 Asia/Shanghai | No suspension or resumption |
| Designated overseas regular close | Obtained | Authorized provider D 08:48 Asia/Shanghai | Separate from after hours |
| Published after-hours price | Obtained | Same provider and time | Compare with same day's regular close |
| Independent discovery source (财联社 / 上证报 / 新华财经) | Obtained | https://example.invalid/synthetic/wire-5 D 08:50 Asia/Shanghai | Discovery only. Verify against exchange page |
| Relevant public remarks | Obtained | Empty list opened at https://example.invalid/synthetic/speech-none-5 | No relevant speech in window. An opened empty list counts as obtained |

B's after-hours decline was observed first. All other required channels were still opened.

## Quotes

| Name | Session | Basis | Original time and zone | Asia/Shanghai | Value | Source | Direct or authorized | Retrieved at | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | Regular close | Prior completed regular close 100 | D-1 16:00 America/New_York | D 05:00 | 101 | Authorized provider | Yes | D 08:48 Asia/Shanghai | Synthetic price |
| B | After hours | Same-day regular close 101 | D-1 18:00 America/New_York | D 07:00 | 96 | Authorized provider | Yes | D 08:48 Asia/Shanghai | Weakness cannot substitute for rule checks |

## Facts (事实)

The fictional exchange notice opened before cutoff lowers a category of margin financing requirement effective D. Include this favorable formal rule. No real notice or official identifier is implied.

B weakened after hours against the regular close. This overseas move did not interrupt exchange checks.

## Unverified leads (未核实线索)

None.

## Implications (含义)

- Funding conditions (资金条件): strengthening (加强). The lower margin requirement reduces concern about further tightening. It gives no buy instruction.
- Material risk: B's after-hours weakness weakens the external reference. Do not convert it to a local opening decline.
- Selling pressure and industry demand: unchanged by this rule in the assessment.

## Independent price observations

- Selling pressure: not assessed
- Peer agreement: not assessed
- Price support: not assessed

News cannot fill these fields.

## Gaps

All required channels obtained. If any board failed, the result would be **check incomplete** (检查不完整) and the following sentence would be unavailable.

Within opened synthetic sources as of D 09:10 Asia/Shanghai, beyond the two listed items, no other verifiable event was found that would change the hypothesis or the four channels of impact.

## Wording check

- Avoided claims of safety or absence of risk: yes
- Orders or sizing: no
