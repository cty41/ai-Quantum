---
case_id: 01-complete-walkthrough
title: One snapshot and four appendices
synthetic: true
real_quotes: false
real_news: false
frozen_as_of: Synthetic day D 15:20 Asia/Shanghai
rule_version: 2026-11-14.2
expects_data: 数据足够、仍新且口径一致
expects_structure: 结构尚可，可继续观察
expects_execution: 按现行规则可以执行所写计划
expects_overall: 结构尚可，可继续观察
---

# Synthetic example 01 — One snapshot and four appendices

Synthetic only. No real quotes or news. Frozen at Synthetic day D 15:20 Asia/Shanghai under rule version 2026-11-14.2.

All names, prices and times are fictional. No validated edge or guaranteed fill. The caller specifies A-share ChiNext, a 20% daily limit and minimum order of 100 shares for SYN001. These assumptions have no live exchange verification.

## Frozen plan v1

- Record ID: SYN-WALK-01
- Holding window: D-3 through D+5
- Price hypothesis: if support survives a sharp decline, keep observing the existing 100 shares. No new entry assessment.
- Sellable quantity: 100 bought D-1, clear of the same-day T+1 restriction on D.
- Protective reference: 9.20 from the completed D-1 pullback low.
- Fees unknown, financing interest unconfirmed.
- Rule version: 2026-11-14.2

## Pre-open append at D 08:40 Asia/Shanghai

At the cutoff the retrieved source `https://example.invalid/synthetic/overnight-anchor` (D 08:36) describes a decline in the anchor's after-hours session following its previous regular close. It establishes neither a sale at an earlier SYN001 high nor a compulsory sale at the open.

- Data: data are sufficient, fresh, and consistent in basis
- Structure: structure not assessed this check
- Execution: the written plan is executable under current rules

## Observation append at D 15:20

Assess closing evidence only. The morning check cannot replace this assessment.

- Source URL: `https://example.invalid/synthetic/syn001-close`
- Retrieved at: D 15:18 Asia/Shanghai
- Data as-of: D regular close
- Session: regular close
- Units: CNY and shares
- Adjustment: unadjusted, including VWAP
- Excerpt: open 10.20, high 10.80, low 9.40, close 10.50. Volume higher against the caller’s 20-day comparison window, excluding today and skipping suspensions.
- Rule version: 2026-11-14.2

The window belongs to this example. No fixed multiple applies. The prior trading day disclosure at `https://example.invalid/synthetic/margin` is as of D-1. Net repayment cannot prove forced liquidation has ended.

- Data: data are sufficient, fresh, and consistent in basis
- Structure: structure still supports continued observation
- Execution: the written plan is executable under current rules

## Hold or exit append at the same cutoff

A completed bar confirms a higher pullback low. Raise the reference from 9.20 to 9.50 based on that D 15:20 evidence. A fill at 9.50 is uncertain and exit may be considered earlier.

- Data: data are sufficient, fresh, and consistent in basis
- Structure: structure still supports continued observation
- Execution: the written plan is executable under current rules

## Review append with the same frozen evidence

No fill or invented P&L. The 100 sellable shares match the minimum. No split into two lots of 50 and no T+1 violation. No rule change or edit to v1. Excluding the ChiNext index here is an explicit non-blocking omission. Continued observation applies only to these 100 shares. Risk has not been ruled out.

- Data: data are sufficient, fresh, and consistent in basis
- Structure: structure still supports continued observation
- Execution: the written plan is executable under current rules
- Overall: structure still supports continued observation
