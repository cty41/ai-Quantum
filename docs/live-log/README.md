# Live trade journal

All executed A-share trades appear here in a single chronological journal per month. See [November 2026](2026-11.md) and [December 2026](2026-12.md). Daily volume counts shares bought and sold that day. Ending holdings require a separate position snapshot.

## Record a trade

Use the [live trade log skill](../../skills/live-trade-log/SKILL.md). The local ledger is `private/live-log.json`. Assign a stable ID to each security, trade date, side and source record. Reuse it for repeated imports. Distinct executions on the same day can have different IDs. Use `summary` only when the broker's daily aggregate is all that is available. Use `fill` for individual executions. Preserve date-only precision when no time is available.

These synthetic commands illustrate the workflow. Substitute your own local paths and IDs.

```text
python3 scripts/live_log.py add --ledger private/demo.json --id demo-buy --symbol 600000 --name 示例 --side buy --date 2026-12-02 --price 10 --shares 100 --grain summary --amount 1000 --publish-size
python3 scripts/live_log.py classify --ledger private/demo.json --id demo-buy --strategy long
python3 scripts/live_log.py report --ledger private/demo.json --month 2026-12
```

Use `short` for short-term, `long` for medium/long-term and `pending` for unclassified trades. When strategy is unspecified, omit strategy and weight and record the fill immediately. Legacy commands with weight retain short-term treatment. Weight is an integer percentage of the strategy subaccount. Use `--publish-size` for quantities and amounts the contributor supplied and authorized for publication. Preserve prior disclosure limits. Monthly reports show disclosed amounts and valid row counts separately for buys and sells. Never count missing amounts as zero.

## Pairing and reconciliation

- Enter a cross-strategy sale as one row pending allocation. Once the user identifies the purchases, allocate each part with `pair --ledger … --id SALE_ID --part BUY_ID=SHARES`. Repeat `--part` as needed. Check the security, T+1, allocation total and available shares. Attribute returns by paired quantities. Calculate win rates only from fully closed round trips within each strategy. Net returns require commission, stamp duty and transfer fees. Verify actual financing interest separately.
- When itemized fills arrive, use `replace --ledger … --id SUMMARY_ID --details local-details.json`. The file contains an array of fill objects, each with a unique `id`, `shares` and `price`. The broker's `amount` is optional. Date, security, side, strategy and other defaults come from the selected summary. Confirm the source correspondence, then reconcile total shares and turnover. Replace the summary once when totals match. Retain the original summary ID locally for traceability. Keep the summary row pending review if details are incomplete or existing pairings need rechecking.
- `report --month YYYY-MM` rebuilds the full monthly journal, strategy labels, pairings and corrections from the local ledger. Preview and reconcile before updating the public page. Maintain one active journal per month here. Keep account IDs, credentials, itemized fees, original screenshots and the complete ledger local.
