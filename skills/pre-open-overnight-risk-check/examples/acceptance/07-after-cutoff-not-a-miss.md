---
case_id: 07-after-cutoff-not-a-miss
title: 合成示例：截止后才发出的发言不视为该次遗漏
synthetic: true
real_quotes: false
real_news: false
expects_status: 完整
must_contain:
  - 合成
  - 不视为该次遗漏
  - 下一个开盘前窗口
must_not_contain:
  - 本次遗漏
  - 周末定时
  - 文号
---

# Synthetic example 07 — Remarks after cutoff are outside the run

All times, quotes, people, rules, sources and events here are fictional (合成). This example is neither market data nor news.

- Skill: `pre-open-overnight-risk-check`
- Record version: synthetic-07
- Original hypothesis: Watch liquidity repair. No new remarks by relevant officeholders appeared before cutoff.
- Display zone: Asia/Shanghai
- Caller cutoff: D 09:10 Asia/Shanghai
- Actual delivery: D 09:08 Asia/Shanghai
- Lookback: D-1 local close to D 09:10 Asia/Shanghai
- Conclusion: complete (完整)

## Required coverage audit

The public remarks list `https://example.invalid/synthetic/speech-before-7` was opened at D 08:55 Asia/Shanghai and contained no new remarks in the window. All remaining required channels were obtained, including Beijing exchange notices.

## Facts (事实)

The sources opened before D 09:10 Asia/Shanghai contained no new remarks.

## Carry to the next window

A transcript first appeared at D 09:40 Asia/Shanghai. Its fictional quotation reads “合成岗位今天才说了这句话。” (“The fictional officeholder only said this today.”) This falls after cutoff and does not count as a miss (不视为该次遗漏). Carry it to the next pre-open window (下一个开盘前窗口) and then check whether the target market has already traded on it. Do not add weekend or intraday schedules.

## Implications (含义)

Keep the original hypothesis intact. The 09:40 remarks cannot enter the 09:10 facts.

## Gaps

None. Within opened sources as of D 09:10 Asia/Shanghai, no verifiable event was found that would change the hypothesis or any of the four channels of impact.
