# Example of recording a purchase

Synthetic example. All figures are illustrative. No actual fills or trading advice.

> User — Log a purchase of 300308 on November 18 at 123.45 with a 30% weight.
>
> Assistant — Was the trade date 2026-11-18? I still need a few details.
> 1. Share count (local ledger only in this example).
> 2. Commission, stamp duty and transfer fee. Leave unavailable fees blank and mark net returns “check incomplete” (检查不完整).
> 3. An optional note without quantities or amounts.
>
> User — Correct. 1,000 shares, commission 5, transfer fee 0.12, no stamp duty.
>
> Assistant — Confirmed at 30% of the strategy subaccount. First run a preview.

```text
python3 scripts/live_log.py add --ledger private/live-log.json \
  --id 2026-11-18-300308-a --symbol 300308 --name 中际旭创 --side buy \
  --date 2026-11-18 --price 123.45 --weight 30 --shares 1000 \
  --commission 5 --stamp-duty 0 --transfer-fee 0.12 --note "首次建仓" --dry-run
```

> Assistant — Once verified, remove `--dry-run` to write to the local ledger. Only the following appears publicly.
>
> `2026-11-18 | 300308 | 中际旭创 | 买入 | 123.45 元 | 30% | 首次建仓`
>
> Should I update `docs/live-log/2026-11.md` now? By default the public page stays unchanged.

Return to the [skill](../SKILL.md).
