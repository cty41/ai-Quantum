# Indicator and data dictionary

Use with [liquidity repair](SKILL.md). The calculations describe geometry and unit conversions. They set no trading thresholds. Unspecified multiples remain unfixed.

## Closing fields

Read only after a completed Shanghai or Shenzhen close. The historical target of about 15:15 Asia/Shanghai carries no timing guarantee. An unfinished official close cannot populate confirmation fields.

| Field | Meaning | Failure handling |
| --- | --- | --- |
| Trading date, quote time, time zone | Completed close represented by the daily bar | Missing time prevents row confirmation. Include dependent judgments under **check incomplete** overall. |
| Open, high, low, close | Four prices of the completed daily bar | If any are missing, omit wick calculations. Include dependent judgments under **check incomplete** overall. |
| Volume | Specify lots, ten-thousand lots or shares | Unknown units prevent comparison. Include dependent judgments under **check incomplete** overall. |
| Turnover | Specify currency and scale, e.g. yuan or hundreds of millions of yuan | Incompatible volume and amount units prevent VWAP calculation. Include dependent judgments under **check incomplete** overall. |
| 20-day average volume | Arithmetic mean over the selected window | With no agreed window or too few observations, omit the multiple. Include dependent judgments under **check incomplete** overall. |
| Lower wick, body, upper wick | See geometry below | Leave blank without all four prices. |
| Close vs open | Whether the close is above or below the open | Used for downgrades only. |
| Failed reversal | Whether a subsequent session breaks the day's low on expanded volume | Before the next day, record “not yet observed” (尚未观察) instead of “no”. |

Use listing currency for prices. A-share volumes commonly appear in lots (1 lot = 100 shares) or ten-thousand lots (万手). Turnover often appears in hundreds of millions of yuan (亿元). Keep units consistent within a table.

For any completed daily bar calculate the following.

- Lower wick ≈ min(open, close) − low
- Body = |open − close|
- Upper wick ≈ high − max(open, close)
- Optional recovery from the intraday low = close − low

Synthetic example without real quotes. With open 10, high 11, low 8 and close 9.5, the lower wick is min(10, 9.5) − 8 = 1.5, body is 0.5 and upper wick is 11 − max(10, 9.5) = 1. These numbers do not define long or short.

Neither local volume expansion nor a long lower wick has a fixed multiple. State whether volume exceeds the last few sessions and whether it ranks highest among the selected 20 completed sessions. State whether the upper wick is equally long and whether the close remains below the open. Downgrade the pattern for an excessively long upper wick or a close below the open.

## Unresolved choices

The four choices below have no defaults. Specify each for the current check or leave it unresolved. With choices unresolved, omit relative-volume multiples and doji classifications. When a judgment depends on an unresolved convention, include **check incomplete** (检查不完整) overall, list affected judgments and never infer safety.

| Item | Status | Options (all unvalidated) |
| --- | --- | --- |
| Include today in the 20 days? | Unresolved | Include today or use the 20 completed daily bars before today. |
| Suspensions | Unresolved | Skip suspended days or count their volume as zero. Identify the method explicitly, as the two averages differ. |
| Adjustments | Unresolved | Specify price and volume adjustments separately. Neither forward nor backward adjustment is assumed. |
| Doji ratio | Unresolved | If using body size relative to the day's range, specify the ratio for this check. No agreed value is supplied. |

## Morning margin financing

Plan around 09:00 Asia/Shanghai with roughly 15 minutes' flexibility either way. Publication by 09:00 is never guaranteed. The data refer to the previous completed trading day and usually appear the following morning. Treat them as T+1 lagged evidence, unsuitable for minute-level flows.

| Field | Use | Limit |
| --- | --- | --- |
| Outstanding margin balance | Compare absolute balance with recent history | A decline cannot establish that forced liquidation has ended. |
| Margin purchases | Daily leveraged buying | Insufficient alone for entry. |
| Margin repayments | Daily repayment amount | Cannot distinguish voluntary repayment, discretionary sales and forced liquidation. |
| Net buying or net repayment | Difference between purchases and repayments, stating sign convention | Net repayment cannot identify forced sales. |
| Balance / float market cap | Supplement absolute balances, report separately | Measures neither account leverage, collateral coverage nor liquidation pressure. A falling price changes the ratio without necessarily changing principal proportionally. |
| Historical balance percentile | Position within the balance's own history | Gives no probability of a bottom. |
| Net principal reduction | Net change in absolute balance | Distinguish from gross repayment turnover, sale proceeds and forced sales. |
| Historical coverage | For a balance trend inspect roughly one to two years. Record pages actually read and dates reached. | Incomplete pagination or uncertain coverage requires **check incomplete**. Balance need not reach zero. |
| Margin purchases / daily turnover | Leveraged participation context | No standalone trade rule. |

Easing (钝化) is qualitative. Net repayment stops accelerating sharply and large net buying does not return on rises. A monotonic daily decline is unnecessary. No amount threshold applies. Large net buying warrants pausing or heightened caution and cannot confirm entry.

For missing, conflicting or stale data, include **check incomplete** overall and list affected judgments. Never infer easing or safety from missing figures. Prefer exchange margin disclosures and use public quote pages for cross-checking only. See [candidate source types](../pre-open-overnight-risk-check/sources.md). No connection is supplied here.

## VWAP

Volume-weighted average price = turnover ÷ shares traded. Convert amounts to yuan and volumes to shares first. Neither (high + low + close) / 3 nor a simple average of open, high, low and close gives this measure.

Synthetic conversion without real quotes. Turnover of 2 亿元 is 200,000,000 yuan. Volume of 40 万手 at 100 shares per lot is 40 × 10,000 × 100 = 40,000,000 shares. VWAP = 200,000,000 / 40,000,000 = 5.00 yuan. Mistaking 400,000 lots for 400,000 shares inflates the result by a factor of 100. If units are unspecified, the adjustment basis is blank or prices use a different adjustment basis, skip the comparison, include **check incomplete** overall and list affected judgments.

Price relative to same-day VWAP only informs intraday hold or exit assessments. There is no assured fill. One loss of VWAP or failed surge alone does not invalidate a hypothesis spanning days to weeks. Preserve prewritten exits already triggered.

## Peer windows

Compare the same completed clock intervals. Report 5-minute and 15-minute directions and pullback highs and lows separately. Cumulative daily moves cannot replace them.

Compare only adjacent, equal-length completed intervals or corresponding historical times for volume. Rising cumulative volume since the open cannot establish expansion within the window. Lower-volume retests and renewed advances on stronger volume provide conditional evidence without proving causation.

A forming bar can provide early warning only. Use completed bars for confirmation.

## Return and session distinctions

| Measure | Basis | Keep separate from |
| --- | --- | --- |
| Change from previous close | Previous completed regular close to now or today's close | Intraday open-to-close return |
| Open to close | Today's open to today's close | Overnight gap |
| Regular close | Close of the market's regular session | Last after-hours trade |
| After hours | Separately timed quotes after that day's regular close | Regular-session gain |

A positive change versus yesterday after a gap up establishes only that price remains above yesterday's close. It cannot establish support after the open.

### Synthetic market context

synthetic: true. All data below are invented. A stock has already triggered “approach” (接近). The 30-day IVs of the CSI 300 ETF and ChiNext ETF rise from 20% and 30% to 21% and 31%. The advancing share drops from 50% to 48%, while the share making intraday lows in the last ten minutes rises from 10% to 12%. Retain “approach” and append “divergence from a weakening market” (与市场转弱分歧). With one IV missing, retain “approach” and add “check incomplete, cannot tell whether both IVs rose”. Record actual numerators and denominators each round. Compare directions on a common universe.

In the next synthetic round the IVs fall to 20% and 30%. Count only earlier trading days' closes in the historical windows. Repeated samples today add no coverage.

| ETF | Current IV | 60-day percentile and coverage | 252-day percentile and coverage | 20-day realized volatility through prior session | IV less realized |
| --- | --- | --- | --- | --- | --- |
| CSI 300 ETF | 20% | 45 days at or below current IV, 75%, 60/60 | Unknown, 60/252 | 22% | −2 percentage points |
| ChiNext ETF | 30% | Unknown, 0/60 | Unknown, 0/252 | 32% | −2 percentage points |

On the same universe, advances fall from 480/1,000 to 460/1,000 and ten-minute new lows rise from 120/1,000 to 130/1,000. Neither round has suspensions or missing names. Breadth weakens but both IVs fall, so the four measures do not jointly indicate market weakening. **Check incomplete** because both 252-day percentiles and the ChiNext ETF's 60-day percentile are unknown. If the previously flagged stock low was 10.00 yuan and the first break trades at 9.99 yuan this round, report signal invalidation now and assess executability separately.
