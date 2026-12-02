"""Offline two-outcome entry comparison. All costs are round-trip CNY/share."""
import argparse

from hold_sell import InputError, as_decimal


def compare(entry, target, downside, win_cost, loss_cost):
    entry, target, downside, win_cost, loss_cost = [
        as_decimal(value, label) for label, value in zip(
            ("entry", "target", "downside", "win_cost", "loss_cost"),
            (entry, target, downside, win_cost, loss_cost),
        )
    ]
    if not 0 < downside < entry < target or min(win_cost, loss_cost) < 0:
        raise ValueError("需要 0 < 下行退出价 < 入场价 < 上行退出价，费用不得为负")
    gain = target - entry - win_cost
    loss = entry - downside + loss_cost
    threshold = loss / (gain + loss) if gain >= 0 else None
    return gain, loss, threshold


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entry")
    parser.add_argument("target")
    parser.add_argument("downsides", nargs="+")
    parser.add_argument("--win-cost", default="0", help="上涨情景往返成本，元/股")
    parser.add_argument("--loss-cost", default="0", help="下跌情景往返成本，元/股")
    args = parser.parse_args()
    try:
        rows = [(price, *compare(args.entry, args.target, price, args.win_cost,
                                 args.loss_cost)) for price in args.downsides]
    except (InputError, ValueError) as exc:
        parser.error(str(exc))
    print("下行退出价 | 上行情景净收益 | 下行情景净损失 | 打平所需胜率")
    for price, gain, loss, threshold in rows:
        rate = "无法打平" if threshold is None else f"{threshold:.1%}"
        print(f"{price} | {gain} | {loss} | {rate}")
    print("假设退出价可成交；T+1、跳空或滑点可能扩大损失。门槛不是实测胜率。")


if __name__ == "__main__":
    main()
