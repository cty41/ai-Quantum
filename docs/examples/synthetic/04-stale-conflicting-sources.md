---
case_id: 04-stale-conflicting-sources
title: Stale and conflicting closes
synthetic: true
real_quotes: false
real_news: false
frozen_as_of: Synthetic day D 15:20 Asia/Shanghai
rule_version: 2026-11-14.2
expects_data: 检查不完整
expects_structure: 本次未评估结构
expects_execution: 检查不完整
expects_overall: 检查不完整
---

# Synthetic example 04 — Stale and conflicting closes

Synthetic only. No real quotes or news. Frozen at Synthetic day D 15:20 Asia/Shanghai under rule version 2026-11-14.2.

The caller's maximum age is 30 minutes. Both pages were opened at D 15:19 and report raw CNY regular closes.

- `https://example.invalid/synthetic/close-a` reports 10.50 as of D.
- `https://example.invalid/synthetic/close-b` reports 8.10 as of D-2, outside the age limit.

Never merge them or choose the convenient one. Staleness and conflict block selection of a close and dependent hold or exit judgments.

- Data: check incomplete
- Structure: structure not assessed this check
- Execution: check incomplete
- Overall: check incomplete
