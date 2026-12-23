# One trade record

Version `2026-11-27`. The shared field set dates to `2026-11-14.2`. Use the version in force at recording time and preserve snapshots including `2026-11-23.1` and `2026-11-14.3`. This manual research process offers no automatic trading, news monitoring or validated edge.

## Append to the same record

Start with the [discipline](strategy.md) for A-share liquidity repair over several trading days to weeks. Save a private [plan](templates/trade-plan.md), including market, board, rule source, sellable quantity and order constraints. Append a [pre-open section](../skills/pre-open-overnight-risk-check/output-template.md), then distinct [entry or observation, hold or exit and review sections](../skills/liquidity-repair/output-template.md). Give each its own cutoff. Freeze the plan and earlier conclusions. Append rule changes as new versions without backfilling subsequent prices or news.

| Shared field | 中文 | Required content |
|---|---|---|
| Record ID | 记录编号 | Case identifier without account or broker |
| Holding window | 持有窗口 | Specific dates or horizon |
| Price hypothesis | 价格假设 | Statement being tested |
| Evidence cutoff | 证据截止 | Latest admissible time in original zone and Asia/Shanghai |
| Sellable quantity | 当前可卖数量 | Under then-current rules, or unknown |
| Protective reference | 保护参考 | Old and current values, completed confirming structure and evidence time, or not established |
| Open gaps | 未关闭缺口 | Separate blocking and non-blocking gaps |
| Rule version | 规则版本 | Version used for this snapshot |

A protective reference flags structural risk. It guarantees no fill and need not be reached before considering exit.

## Three separate answers at every check

Use the user's language. The Chinese values also remain valid in existing fixture headers.

| Question | English | 中文 |
|---|---|---|
| Data | data are sufficient, fresh, and consistent in basis | 数据足够、仍新且口径一致 |
| Data or execution | check incomplete | 检查不完整 |
| Structure | structure still supports continued observation | 结构尚可，可继续观察 |
| Structure | structure has weakened | 结构转弱 |
| Structure | structure has failed | 结构破坏 |
| Structure | structure not assessed this check | 本次未评估结构 |
| Structure | cannot raise the protective reference yet | 尚不可上移保护参考 |
| Execution | the written plan is executable under current rules | 按现行规则可以执行所写计划 |
| Execution | plan not executable under current rules | 计划按现行规则不可执行 |

The overall conclusion may span several sentences. Include **check incomplete** (检查不完整) and list affected judgments for missing, stale or conflicting evidence or unresolved required conventions. Never imply risk has cleared. Blocking gaps prevent the dependent question from passing, a new purchase from qualifying and the overall plan from being called executable.

- Missing board limits or minimum order size leave sale feasibility incomplete. Known rules with a gap or limit-down preventing the assumed reference fill make that plan unexecutable.
- Missing or mixed adjustment bases block price versus VWAP. An unresolved 20-day window blocks relative volume. Treating a reference as an actual sale is also a blocking error.
- Disclose non-blocking omissions without negating independent findings. Examples include an expressly excluded index, discarded old news and fields explicitly marked inapplicable to this question.

## Evidence and optional additions

For every core item use the [evidence contract](evidence-contract.md). Record Source URL or official page ID, Retrieved at, Data as-of, Session (regular close, after-hours, futures, closed-market quote or specified other), Units, Adjustment or corporate-action basis, Excerpt or data fragment, and Rule version. Mark inapplicable fields explicitly. If only a snippet or cache is available or the page failed to open, identify that status and mark dependent judgments incomplete.

Append external or overnight observations only for retrieved sources and times. An overnight drop proves neither the ability to sell at an earlier high nor an obligation to sell at the open.

Append [hold versus sell now](hold-sell-compare.md) to the same record. Keep evidence, structure and execution separate. A break-even threshold gives no measured probability. Write “cannot estimate” and include **check incomplete** when actual expectation cannot be estimated.

In the [review](templates/review.md), separate the spread against recorded costs and fills, compliance with then-current rules and any new rule proposal. Unknown fees or interest preclude audited net results.

## Examples

Compare [synthetic walkthrough 01](examples/synthetic/01-complete-walkthrough.md) with [02 through 06](examples/synthetic/README.md). None contains real quotes or news. The earlier [300308 case](cases/300308-2026-11.md) predates this template. Never retrofit the 2026-11-14.2 fields. Its self-reported spread of roughly 6.94% and discussed high of CNY 567.89 establish neither an edge nor an achievable fill.
