# Public example group — Yi Zhong Tian (易中天)

These listed securities illustrate [liquidity repair](../SKILL.md). This page contains no positions, costs, fills or historical price levels. Levels go stale. Mark zones afresh with current dates on a private plan card.

The [machine-readable example configuration](config.example.yaml) has no active scheduling.

## Securities

| Code | Local name | Role here |
| --- | --- | --- |
| 300308 | 中际旭创 | Target |
| 300502 | 新易盛 | Peer |
| 300394 | 天孚通信 | Peer |
| 399006 | 创业板指 | Optional ChiNext Index comparator |

The nickname 易中天 identifies this optical-module example group only. Choose peers for each sector and case.

## Two distinct closing checks

Neither check is deployed here.

**Original pattern alert.** After the completed close, look only at the target for locally elevated volume and a long lower wick together. No fixed multiples apply. Downgrade an excessively long upper wick or a close below the open. Ordinary days may pass silently. Silence cannot establish safety. This rule alone does not initiate volume reports for all three stocks.

**Later daily volume comparison.** From 2026-11-13 the requested extension compares volumes of 300308, 300502 and 300394 after each Shanghai/Shenzhen trading day using common units and the same 20-day method. The historical target of 15:15 Asia/Shanghai does not imply a running job or guaranteed result.

The configuration leaves today's inclusion in the 20-day window, suspension treatment, adjustment basis and doji ratio unresolved. Do not compute multiples with unresolved inputs. If any judgment depends on an unresolved choice, include **check incomplete** (检查不完整) overall and list the affected judgments. Never infer safety.

## Peer comparison

Compare directions, pullback highs and lows across the same completed 5-minute and 15-minute windows for all three stocks and the index if selected. Daily returns alone are insufficient.

Record simultaneous weakness as sector risk and isolated weakness in 300308 as stock-specific divergence. If 新易盛 and 天孚通信 still make new lows together, a solitary bounce in 中际旭创 cannot establish that pressure has passed. Flag new highs in 中际旭创 without peer confirmation or marked underperformance against the ChiNext Index as supplementary warnings. State explicitly if the index was omitted.

## Constructing zones without fixed prices

For 中际旭创 mark only dated trading areas associated with the current sharp decline on the private record.

1. Nearby obstacle being absorbed — the open, close and high of the most recent locally high-volume day.
2. Next layer — overlapping lows and closing ranges in several sessions before the decline.
3. Farther layer — an earlier lost trading band. It gains relevance only after price action supports the preceding layer.

Check whether nearby daily gaps have filled. A filled gap provides no argument that a gap must fill. Without price-by-price volume data these zones cannot identify volume peaks. They carry no guaranteed targets. Prices are deliberately omitted.

## Financing and failures

Around 09:00 Asia/Shanghai, allowing roughly 15 minutes either way, check the prior trading day's financing. If unpublished, record the gap and do not claim easing in any of the three. Net repayment cannot identify forced liquidation. Easing requires neither a monotonic decline in net repayment nor a zero balance. Separate absolute balance from its ratio to float value. That ratio measures neither account leverage nor liquidation pressure. This example provides no historical financing figures.

Missing or stale core fields, conflicting units or disagreeing sources require **check incomplete** overall and a list of affected judgments. Never treat them as proof of safety.
