# Hold versus sell examples

Pass a file below to `python3 scripts/hold_sell.py`. Synthetic inputs contain no real quotes. The retrospective provides neither broker verification nor universal thresholds. See the [calculation](../../hold-sell-compare.md).

| File | Expected result |
|---|---|
| [synthetic-unknown.json](synthetic-unknown.json) | Zero-cost teaching, probability omitted. Threshold available, actual expectation cannot be estimated. |
| [synthetic-positive.json](synthetic-positive.json) | Assumed p = 0.8 produces positive conditional increment without a hold instruction. |
| [synthetic-negative.json](synthetic-negative.json) | Assumed p = 0.2 produces negative conditional increment without a sell instruction. |
| [synthetic-costs-sensitivity.json](synthetic-costs-sensitivity.json) | Explicit hypothetical fees with variations in p, upper outcome and slippage. No current exchange rates implied. |
| [zhongji-2026-11-12-teaching.json](zhongji-2026-11-12-teaching.json) | Retrospective at 2026-11-12 10:59:30 Asia/Shanghai. P0 = 546.62, upper 553, lower 544, 541 or 537, 100 shares, no additional costs. Thresholds of 29.1%, 46.8% and 60.1% are conditional, not measured probabilities. |
| [invalid-probability.json](invalid-probability.json) | Reject p = 1.2 without clipping. |
| [invalid-nan.json](invalid-nan.json) | Reject NaN. |
| [invalid-quantity.json](invalid-quantity.json) | Reject zero quantity. |

The retrospective excludes the subsequently reported CNY 547.50 sale. Exact execution time is unknown. The discussion of realizing gains followed a failure to reclaim 553 and weakening peers. No superior expected exit price was established. See the [300308 case](../../cases/300308-2026-11.md).
