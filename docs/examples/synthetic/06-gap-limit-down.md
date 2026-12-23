---
case_id: 06-gap-limit-down
title: Gap to limit down
synthetic: true
real_quotes: false
real_news: false
frozen_as_of: Synthetic day D 09:25 Asia/Shanghai
rule_version: 2026-11-14.2
expects_data: 数据足够、仍新且口径一致
expects_structure: 尚不可上移保护参考
expects_execution: 计划按现行规则不可执行
expects_overall: 计划按现行规则不可执行
---

# Synthetic example 06 — Gap to limit down

Synthetic only. No real quotes or news. Frozen at Synthetic day D 09:25 Asia/Shanghai under rule version 2026-11-14.2.

Frozen plan v1 specifies A-shares, a caller-supplied 10% board limit, minimum order 100 shares and 100 sellable. The D-1 completed pullback low sets a reference of 10.00. Preserve the original intent to consider selling on a break of 10.00.

- Source URL: `https://example.invalid/synthetic/open-limit`
- Retrieved at: D 09:25 Asia/Shanghai
- Data as-of: D 09:25
- Session: opening auction result
- Units: CNY and shares
- Adjustment: unadjusted
- Excerpt: opened at the stated lower limit of 9.00, no trade at 10.00
- Rule version: 2026-11-14.2

No higher completed pullback low. An assumed sale at 10.00 is the blocking error. No non-blocking omissions. The reference is neither a fill nor a required waiting point. Reassess actual post-open structure. Missing limits or minimum order size would instead make sale feasibility **check incomplete**.

- Data: data are sufficient, fresh, and consistent in basis
- Structure: cannot raise the protective reference yet
- Execution: plan not executable under current rules
- Overall: plan not executable under current rules
