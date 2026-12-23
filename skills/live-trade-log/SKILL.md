---
name: live-trade-log
description: "Log confirmed A-share fills, maintain the local ledger and generate one monthly journal with per-strategy statistics (实盘记录、记一笔、更新实盘、成交汇总、逐笔成交、部分卖出、买卖配对)."
---

# Live trade log

Reply in the user's language unless they request another language. For Chinese requests, retain the journal terms 待分类 (pending classification), 待配对 (pending pairing) and 检查不完整 (check incomplete). Keep command values unchanged. Use this entry point for requests to log a trade, update the journal or process a confirmed broker summary. See the [trade journal](../../docs/live-log/README.md) for fields, commands and monthly reports.

1. Verify trade date, security, side, execution price and source granularity. Record confirmed fills directly from the evidence. For plans or open orders, confirm execution first. Use `summary` only when individual executions are unavailable. Use a stable execution ID per fill and a stable ID based on date, security, side and source for daily summaries. Reuse IDs on retry.
2. Mark the strategy as short-term, medium/long-term or pending. Record fills even if strategy or weight is unknown. Use `classify` on the original row once the strategy is specified. Identify a margin purchase by its financing method and use the user's stated holding strategy.
3. Keep sales with unclear allocation pending. Run `pair` once the user identifies the purchases and quantities. Preserve existing ledger pairings. When itemized fills arrive for a summary, reconcile them before using `replace`. Count turnover once.
4. Generate the full monthly journal from the local ledger with `report --month`. Check buy and sell amount coverage, unresolved items and fully closed round trips by strategy. Confirm publication scope before updating the same monthly page. Publish shares and amounts only with authorization. Retain historical disclosure limits. Keep original screenshots, account data, the ledger and fee details local.
5. Run repository documentation checks and live-log regression tests before committing. Publish or push only with user authorization. The program processes completed trades only.

Legacy command examples cover [a purchase](examples/01-record-buy.md), [a partial sale](examples/02-partial-sell.md) and [missing fees](examples/03-missing-fees.md).
