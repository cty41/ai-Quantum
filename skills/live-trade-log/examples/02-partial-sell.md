# Example of a partial sale

Synthetic example. All figures are illustrative. No actual fills or trading advice.

> User — Log a sale of 400 shares of 300308 on November 20 at 130.
>
> Assistant — Choose from the open trades.
>
> - `2026-11-18-300308-a` | 300308 中际旭创 | Bought 2026-11-18 | Weight 30%
>
> Is this the matching purchase? Was the weight still 30% at sale? Do you have commission, stamp duty and transfer fee?
>
> User — Yes, 30%. Commission 2, stamp duty 2.6, transfer fee 0.05.
>
> Assistant — The sale on 2026-11-20 follows the purchase on 2026-11-18, satisfying T+1. With 600 shares remaining, the trade stays open. It appears in the transaction table only and is excluded from closed round-trip totals.

```text
python3 scripts/live_log.py add --ledger private/live-log.json \
  --id 2026-11-20-300308-b --symbol 300308 --name 中际旭创 --side sell \
  --entry 2026-11-18-300308-a --date 2026-11-20 --price 130 --weight 30 \
  --shares 400 --commission 2 --stamp-duty 2.6 --transfer-fee 0.05 --note "减仓"
```

> Assistant — Recorded `2026-11-20-300308-b`. The open count will show 1. Closed trades and return totals remain unchanged.

Return to the [skill](../SKILL.md).
