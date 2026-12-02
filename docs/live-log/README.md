# 实盘流水

A 股实盘成交统一进入本目录，每月一份按日期排列的流水。[2026 年 11 月](2026-11.md) · [2026 年 12 月](2026-12.md)。当日成交量记录当日买卖的数量，期末持仓量须另有持仓快照。

## 怎么记一笔

使用[实盘记录技能](../../skills/live-trade-log/SKILL.md)。本地账本为 `private/live-log.json`。每个证券、成交日、方向和来源记录使用稳定编号，重复导入沿用原编号。同一天真实发生的多笔成交可以有不同编号。仅有券商当日汇总时选 `summary`，逐笔成交选 `fill`。来源没有提供时刻时保留日期粒度。

以下为合成命令示例；使用自己的本地路径和编号。

```text
python3 scripts/live_log.py add --ledger private/demo.json --id demo-buy --symbol 600000 --name 示例 --side buy --date 2026-12-02 --price 10 --shares 100 --grain summary --amount 1000 --publish-size
python3 scripts/live_log.py classify --ledger private/demo.json --id demo-buy --strategy long
python3 scripts/live_log.py report --ledger private/demo.json --month 2026-12
```

策略为 `short`（短线）、`long`（中长线）或 `pending`（待分类）。策略未说明时省略策略和权重，成交立即入账。旧的带权重命令沿用短线口径；权重是策略子账户整数百分比。记录人提供并授权公开的数量与成交额使用 `--publish-size`，旧记录保留已公开范围。月报按买、卖分别给出已公开金额与有效行数。缺失金额不按零处理。

## 配对与核对

- 跨策略卖出先记一行，标为待配对。使用者指定买入后，用 `pair --ledger … --id 卖出编号 --part 买入编号=股数` 逐项分配，可重复给 `--part`。校验证券、T+1、分配合计和可用股数。已配数量用于归属收益；胜率只按各策略已平回合统计。净收益需佣金、印花税和过户费齐全，实际融资利息另行核对。
- 汇总收到明细后，使用 `replace --ledger … --id 汇总编号 --details 本地明细.json`。文件是逐笔对象数组，每行含独立的 `id`、`shares` 和 `price`，可给券商 `amount`。日期、证券、方向、策略等默认继承所选汇总。先确认来源对应关系，再核对总股数和总成交额。匹配后一次替换，原汇总编号留在本地供追溯。资料不齐或已有关联配对需要重新核实时，保留汇总行并标记待核。
- `report --month YYYY-MM` 生成整份月报，策略标签、买卖配对和更正均从本地账本重建。先预览及核对再更新公开页。单月只维护这里的一份有效流水。账户标识、凭证、费用明细、原始截图与完整账本留在本地。
