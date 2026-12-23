# Example with incomplete fees

Synthetic example. All figures are illustrative. No actual fills or trading advice.

> User — Log the sale of my entire position in 600000 at CNY 9 on November 26. I don't know the fees yet because the broker statement isn't available.
>
> Assistant — Does this close purchase `2026-11-25-600000-a`, all 2,000 shares, still at a 20% weight?
>
> User — Yes. The fees are still unavailable.
>
> Assistant — Leave all three fees blank. Calculate gross returns as usual and leave net returns blank with “check incomplete” (检查不完整). When the statement arrives, fill in `fees` locally for this trade and rerun `report`. Leave previously published history unchanged. Never estimate fees.

```text
python3 scripts/live_log.py add --ledger private/live-log.json \
  --id 2026-11-26-600000-b --symbol 600000 --name 浦发银行 --side sell \
  --entry 2026-11-25-600000-a --date 2026-11-26 --price 9 --weight 20 \
  --shares 2000 --note "止损，费用待补"
```

> Assistant — After recording, the net return column in the round-trip table shows “—（检查不完整）” and the summary flags missing fees. Never estimate fees.

Return to the [skill](../SKILL.md).
