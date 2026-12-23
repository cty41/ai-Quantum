---
case_id: 05-mixed-adjustment-vwap
title: Mixed adjustment bases
synthetic: true
real_quotes: false
real_news: false
frozen_as_of: Synthetic day D 10:30 Asia/Shanghai
rule_version: 2026-11-14.2
expects_data: 检查不完整
expects_structure: 本次未评估结构
expects_execution: 检查不完整
expects_overall: 检查不完整
---

# Synthetic example 05 — Mixed adjustment bases

Synthetic only. No real quotes or news. Frozen at Synthetic day D 10:30 Asia/Shanghai under rule version 2026-11-14.2.

Both sources opened D 10:28 report D 10:25 data in CNY and shares during continuous trading. The unfinished bar can warn only.

- `https://example.invalid/synthetic/vwap` gives raw traded value divided by shares of 10.00 CNY per share.
- `https://example.invalid/synthetic/last` gives a forward-adjusted last price of 10.40.

A missing basis would also block comparison. Here the two known bases conflict. Do not judge relative position versus VWAP or dependent hold or exit decisions.

- Data: check incomplete
- Structure: structure not assessed this check
- Execution: check incomplete
- Overall: check incomplete
