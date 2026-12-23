---
case_id: 03-unresolved-window-multiple
title: Unresolved volume window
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

# Synthetic example 03 — Unresolved volume window

Synthetic only. No real quotes or news. Frozen at Synthetic day D 15:20 Asia/Shanghai under rule version 2026-11-14.2.

The snapshot specifies raw prices but leaves today’s inclusion and suspension handling open. Reject the proposed 2.4× average volume as an error. Do not report it as evidence or calculate a multiple.

Retain only volume in shares at the regular close from `https://example.invalid/synthetic/syn001-volume`, retrieved D 15:18. Mark the multiple “not calculated due to unresolved basis”. This blocks the expansion judgment and any entry or holding argument relying on it.

- Data: check incomplete
- Structure: structure not assessed this check
- Execution: check incomplete
- Overall: check incomplete
