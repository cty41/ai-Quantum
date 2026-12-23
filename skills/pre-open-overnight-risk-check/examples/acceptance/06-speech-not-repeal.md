---
case_id: 06-speech-not-repeal
title: 合成示例：窗口内已公开的发言记下原话和首次公开时间
synthetic: true
real_quotes: false
real_news: false
expects_status: 完整
must_contain:
  - 合成
  - 口头缓和不是废止规则
  - 人物支持不是复职
must_not_contain:
  - 规则已经废止
  - 已经复职
  - 文号
---

# Synthetic example 06 — Remarks, rule status and appointments

All times, quotes, people, rules, sources and events here are fictional (合成). This example is neither market data nor news.

- Skill: `pre-open-overnight-risk-check`
- Record version: synthetic-06
- Original hypothesis: An export restriction remains effective and no personnel change has occurred in the relevant role.
- Display zone: Asia/Shanghai
- Caller cutoff: D 09:10 Asia/Shanghai
- Actual delivery: D 09:04 Asia/Shanghai
- Watchlist: local subject A
- Lookback: D-1 local close to D 09:10 Asia/Shanghai
- Conclusion: complete (完整)

## Required coverage audit

All nine channels obtained. The transcript `https://example.invalid/synthetic/transcript-6` was retrieved D 08:52 Asia/Shanghai. The Beijing board was opened and contained no relevant rule in the window.

## Facts (事实)

The transcript first became public on D-1 at 21:00 Asia/Shanghai, after the previous local close and before cutoff. Include it in this window.

The fictional press conference Q&A reads “我们希望相关方保持沟通。” (“We hope the parties involved will stay in touch.”) This is a remark. The page records no formal change, repeal, restoration or appointment.

During the same window, `https://example.invalid/synthetic/rule-still-6` still showed the export restriction in effect. No appointment notice was available.

## Unverified leads (未核实线索)

None.

## Implications (含义)

- Evidence: direct words from an official transcript plus the effective rule page.
- Industry demand: neutral. Softer rhetoric does not repeal a rule (口头缓和不是废止规则).
- Material risk: neutral. An endorsement does not reinstate an individual (人物支持不是复职).
- Selling pressure and funding conditions: not assessed.

## Gaps

None. Record the pre-cutoff quotation without inferring any change in rule or employment status.
