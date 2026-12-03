#!/usr/bin/env python3
"""Append-only live trade ledger and sanitized public Markdown.

The ledger keeps private fields (shares, fees). Only the public caliber is
rendered: date, code, name, side, price, integer strategy-subaccount weight,
note. This script never fetches quotes and never places orders.

    python3 scripts/live_log.py add --ledger private/live-log.json --id ... --symbol 300308 ...
    python3 scripts/live_log.py report --ledger private/live-log.json
    python3 scripts/test_live_log.py
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


SCHEMA = "ai-quantum-live-log/1"
DEFAULT_TIMEZONE = "Asia/Shanghai"
SIDES = {"buy": "买入", "sell": "卖出"}
FEE_KEYS = ("commission", "stamp_duty", "transfer_fee")
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,31}$")
SYMBOL_RE = re.compile(r"^\d{6}(\.(SH|SZ|BJ))?$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
AMOUNT_LABELS = ("股数", "佣金", "印花税", "过户费")


class InputError(Exception):
    def __init__(self, errors: list[str]) -> None:
        self.errors = errors
        super().__init__("; ".join(errors))


def parse_document(text: str):
    if re.search(r"(?<![A-Za-z])[+-]?(?:NaN|Infinity|Inf)(?![A-Za-z])", text):
        raise InputError(["数字不是有限值：拒绝 NaN 和 Infinity，不把它们改成 0"])
    try:
        return json.loads(text, parse_float=Decimal, parse_int=Decimal)
    except json.JSONDecodeError as exc:
        raise InputError([f"JSON 无法解析：{exc}"]) from exc


def as_decimal(value, path: str) -> Decimal:
    if isinstance(value, bool) or value is None:
        raise InputError([f"{path} 不是有限数字"])
    if isinstance(value, Decimal):
        number = value
    elif isinstance(value, int):
        number = Decimal(value)
    elif isinstance(value, str):
        token = value.strip()
        if token.lower() in {"nan", "+nan", "-nan", "inf", "+inf", "-inf", "infinity", "+infinity", "-infinity", "snan"}:
            raise InputError([f"{path} 不是有限数字"])
        try:
            number = Decimal(token)
        except InvalidOperation as exc:
            raise InputError([f"{path} 不是有限数字"]) from exc
    else:
        raise InputError([f"{path} 不是有限数字"])
    if not number.is_finite():
        raise InputError([f"{path} 不是有限数字"])
    return number


def require_text(value, path: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise InputError([f"{path} 必须是非空字符串"])
    return value.strip()


def money(number: Decimal) -> str:
    text = format(number, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text if text else "0"


def percent_1(number: Decimal) -> str:
    quantized = (number * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    if quantized == 0:
        quantized = Decimal("0.0")
    return format(quantized, "f")


def percent_text(number: Decimal) -> str:
    return percent_1(number) + "%"


def signed_percent_text(number: Decimal) -> str:
    text = percent_1(number)
    if number > 0:
        return "+" + text + "%"
    return text + "%"


def parse_date(value, path: str) -> date:
    text = require_text(value, path)
    if not DATE_RE.match(text):
        raise InputError([f"{path} 必须是 YYYY-MM-DD，收到 {text}"])
    try:
        parsed = date.fromisoformat(text)
    except ValueError as exc:
        raise InputError([f"{path} 不是有效日期：{text}"]) from exc
    if parsed.isoformat() != text:
        raise InputError([f"{path} 必须是 YYYY-MM-DD，收到 {text}"])
    return parsed


def integral(value, path: str, low: int, high: int | None = None) -> int:
    number = as_decimal(value, path)
    if number != number.to_integral_value():
        raise InputError([f"{path} 必须是整数，收到 {money(number)}"])
    result = int(number)
    if result < low or (high is not None and result > high):
        bounds = f"{low} 到 {high}" if high is not None else f"不小于 {low}"
        raise InputError([f"{path} 必须在 {bounds}，收到 {result}"])
    return result


def parse_fees(raw, path: str) -> dict[str, Decimal | None]:
    fees: dict[str, Decimal | None] = {key: None for key in FEE_KEYS}
    if raw is None:
        return fees
    if not isinstance(raw, dict):
        raise InputError([f"{path} 必须是对象，含 commission、stamp_duty、transfer_fee"])
    extra = sorted(set(raw) - set(FEE_KEYS))
    if extra:
        raise InputError([f"{path} 含未知费用项：{'、'.join(extra)}"])
    for key in FEE_KEYS:
        if key not in raw or raw[key] is None:
            continue
        value = as_decimal(raw[key], f"{path}.{key}")
        if value < 0:
            raise InputError([f"{path}.{key} 不能为负"])
        fees[key] = value
    return fees


def normalize_trade(raw, index: int) -> dict:
    if not isinstance(raw, dict):
        raise InputError([f"trades[{index}] 必须是对象"])
    prefix = f"trades[{index}]"
    trade: dict = {}
    trade["id"] = require_text(raw.get("id"), f"{prefix}.id")
    if not ID_RE.match(trade["id"]):
        raise InputError([f"{prefix}.id 只能含字母、数字、点、下划线、短横线，最长 32"])
    trade["symbol"] = require_text(raw.get("symbol"), f"{prefix}.symbol")
    if not SYMBOL_RE.match(trade["symbol"]):
        raise InputError([f"{prefix}.symbol 必须是 6 位代码，可带 .SH/.SZ/.BJ"])
    trade["name"] = require_text(raw.get("name"), f"{prefix}.name")
    if "\n" in trade["name"]:
        raise InputError([f"{prefix}.name 不能换行"])
    trade["side"] = require_text(raw.get("side"), f"{prefix}.side")
    if trade["side"] not in SIDES:
        raise InputError([f"{prefix}.side 只能是 buy 或 sell"])
    trade["trade_date"] = require_text(raw.get("trade_date"), f"{prefix}.trade_date")
    parse_date(trade["trade_date"], f"{prefix}.trade_date")
    trade["price"] = as_decimal(raw.get("price"), f"{prefix}.price")
    if trade["price"] <= 0:
        raise InputError([f"{prefix}.price 必须大于 0"])
    strategy = raw.get("strategy", "short")
    if strategy not in ("short", "long", "pending"):
        raise InputError(["未知策略"])
    trade["strategy"] = strategy
    trade["grain"] = raw.get("grain", "fill")
    if trade["grain"] not in ("fill", "summary"):
        raise InputError(["未知成交粒度"])
    trade["publish_size"] = raw.get("publish_size", False)
    if not isinstance(trade["publish_size"], bool):
        raise InputError(["publish_size 必须为布尔值"])
    trade["amount"] = None if raw.get("amount") is None else as_decimal(raw["amount"], "amount")
    if trade["amount"] is not None and trade["amount"] <= 0:
        raise InputError(["成交额必须大于零"])
    weight = raw.get("weight")
    trade["weight"] = None if weight is None else integral(weight, f"{prefix}.weight", 1, 100)
    allocation = raw.get("allocation", {})
    if not isinstance(allocation, dict):
        raise InputError(["配对必须给出买入编号与数量"])
    trade["allocation"] = {k: integral(v, "配对股数", 1) for k, v in allocation.items()}
    trade["review"] = raw.get("review", False)
    if not isinstance(trade["review"], bool):
        raise InputError(["review 必须为布尔值"])
    trade["replaces"] = raw.get("replaces")
    if trade["replaces"] is not None and not ID_RE.fullmatch(require_text(trade["replaces"], "replaces")):
        raise InputError(["来源编号无效"])
    shares = raw.get("shares")
    trade["shares"] = None if shares is None else integral(shares, f"{prefix}.shares", 1)
    trade["fees"] = parse_fees(raw.get("fees"), f"{prefix}.fees")
    entry_id = raw.get("entry_id")
    entry_ids = raw.get("entry_ids")
    if trade["side"] == "buy":
        if entry_id is not None or entry_ids is not None or allocation:
            raise InputError([f"{prefix}.entry_id 只能出现在卖出"])
        trade["entry_ids"] = []
    else:
        if entry_id is not None and entry_ids is not None:
            raise InputError([f"{prefix} 只能给 entry_id 或 entry_ids 其中一个"])
        if entry_ids is not None:
            if not isinstance(entry_ids, list) or not entry_ids:
                raise InputError([f"{prefix}.entry_ids 必须是非空数组"])
            resolved = [require_text(item, f"{prefix}.entry_ids") for item in entry_ids]
        else:
            resolved = [require_text(entry_id, f"{prefix}.entry_id")] if entry_id is not None else []
        if allocation:
            if resolved or sum(trade["allocation"].values()) != trade["shares"]:
                raise InputError(["按买入分配的数量必须等于卖出股数，且不能同时指定 entry"])
            resolved = list(allocation)
        if len(set(resolved)) != len(resolved):
            raise InputError([f"{prefix} 的 entry_ids 有重复"])
        trade["entry_ids"] = resolved
    note = raw.get("note", "")
    if note is None:
        note = ""
    if not isinstance(note, str):
        raise InputError([f"{prefix}.note 必须是字符串"])
    trade["note"] = note.strip()
    return trade


def validate_document(document) -> dict:
    if not isinstance(document, dict):
        raise InputError(["账本必须是一个对象"])
    if document.get("schema") != SCHEMA:
        raise InputError([f"schema 必须是 {SCHEMA}"])
    timezone = document.get("timezone", DEFAULT_TIMEZONE)
    if timezone != DEFAULT_TIMEZONE:
        raise InputError([f"timezone 必须是 {DEFAULT_TIMEZONE}"])
    synthetic = document.get("synthetic", False)
    if not isinstance(synthetic, bool):
        raise InputError(["synthetic 必须是 true 或 false"])
    raw_trades = document.get("trades")
    if not isinstance(raw_trades, list):
        raise InputError(["trades 必须是数组"])
    errors: list[str] = []
    trades: list[dict] = []
    for index, raw in enumerate(raw_trades):
        try:
            trades.append(normalize_trade(raw, index))
        except InputError as exc:
            errors.extend(exc.errors)
    if errors:
        raise InputError(errors)

    ids: dict[str, dict] = {}
    for trade in trades:
        if trade["id"] in ids:
            errors.append(f"id 重复：{trade['id']}")
        ids[trade["id"]] = trade
    for trade in trades:
        if trade["side"] != "sell":
            continue
        sell_day = parse_date(trade["trade_date"], f"{trade['id']}.trade_date")
        for entry_id in trade["entry_ids"]:
            entry = ids.get(entry_id)
            if entry is None:
                errors.append(f"{trade['id']} 的 entry_id 不存在：{entry_id}")
                continue
            if entry["side"] != "buy":
                errors.append(f"{trade['id']} 的 entry_id 必须指向买入：{entry_id}")
                continue
            if entry["symbol"] != trade["symbol"]:
                errors.append(f"{trade['id']} 与 {entry['id']} 的代码不一致")
            buy_day = parse_date(entry["trade_date"], f"{entry['id']}.trade_date")
            if sell_day <= buy_day:
                errors.append(f"{trade['id']} 卖出日不晚于买入日，违反 T+1：{trade['trade_date']} <= {entry['trade_date']}")

    archived_ids = {row["id"] for row in document.get("replaced_summaries", [])}
    if archived_ids.intersection(ids):
        errors.append("汇总编号已被替换，不能再次使用")
    # A sell may cover several buys, so the oversell check runs per connected
    # group of buys rather than per buy.
    parent = {trade["id"]: trade["id"] for trade in trades if trade["side"] == "buy"}

    def find(node: str) -> str:
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    def union(left: str, right: str) -> None:
        left_root, right_root = find(left), find(right)
        if left_root != right_root:
            parent[right_root] = left_root

    for trade in trades:
        if trade["side"] != "sell":
            continue
        refs = [entry_id for entry_id in trade["entry_ids"] if entry_id in parent]
        for other in refs[1:]:
            union(refs[0], other)

    group_shares: dict[str, int | None] = {}
    for trade in trades:
        if trade["side"] != "buy":
            continue
        root = find(trade["id"])
        if root not in group_shares:
            group_shares[root] = trade["shares"]
        elif group_shares[root] is None or trade["shares"] is None:
            group_shares[root] = None
        else:
            group_shares[root] = group_shares[root] + trade["shares"]

    group_sold: dict[str, int] = {}
    for trade in trades:
        if trade["side"] != "sell" or trade["shares"] is None:
            continue
        roots = {find(entry_id) for entry_id in trade["entry_ids"] if entry_id in parent}
        for root in roots:
            group_sold[root] = group_sold.get(root, 0) + trade["shares"]

    for root, shares in group_shares.items():
        if shares is None:
            continue
        if group_sold.get(root, 0) > shares:
            errors.append(f"{root} 卖出合计超过买入股数")
    used = {}
    legacy_pooled = set()
    for trade in trades:
        refs = trade["entry_ids"]
        if not refs:
            continue
        if trade["allocation"]:
            parts = trade["allocation"]
        elif len(refs) == 1 and trade["shares"] is not None:
            parts = {refs[0]: trade["shares"]}
        else:
            legacy_pooled.update(refs)
            parts = {}
        for ref, quantity in parts.items():
            used[ref] = used.get(ref, 0) + quantity
        if not trade["allocation"] and any(ids.get(ref, {}).get("strategy") != trade["strategy"] for ref in refs):
            errors.append("跨策略配对必须指定每笔数量")
    for ref, quantity in used.items():
        bought = ids.get(ref, {}).get("shares")
        if bought is not None and quantity > bought:
            errors.append(f"{ref} 配对超过剩余股数")
    for trade in trades:
        if trade["allocation"] and trade["strategy"] != "pending" and any(
            ids.get(ref, {}).get("strategy") != trade["strategy"] for ref in trade["allocation"]
        ):
            errors.append("卖出的策略标签与分配不符，跨策略拆分须使用待分类标签")
        if any(ids.get(ref, {}).get("shares") is None for ref in trade["allocation"]):
            errors.append("配对前请补齐对应买入股数")
        if trade["allocation"] and legacy_pooled.intersection(trade["allocation"]):
            errors.append("请先明确旧合并卖出的逐笔数量")
        if any(ids.get(ref, {}).get("strategy") == "pending" for ref in trade["entry_ids"]):
            errors.append("请先分类对应买入")
    if errors:
        raise InputError(errors)
    return {
        "schema": SCHEMA,
        "timezone": timezone,
        "synthetic": synthetic,
        "trades": trades,
        "replaced_summaries": document.get("replaced_summaries", []),
    }


def load_ledger(text: str) -> dict:
    return validate_document(parse_document(text))


def build_round_trips(trades: list[dict]) -> tuple[list[dict], list[dict], int]:
    """Return (closed round trips, open buys, incomplete open count).

    A sell may reference several buys; a round is a connected group of buys
    joined by shared sells.
    """
    buys = [trade for trade in trades if trade["side"] == "buy"]
    parent = {buy["id"]: buy["id"] for buy in buys}

    def find(node: str) -> str:
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    def union(left: str, right: str) -> None:
        left_root, right_root = find(left), find(right)
        if left_root != right_root:
            parent[right_root] = left_root

    for trade in trades:
        if trade["side"] != "sell":
            continue
        refs = [entry_id for entry_id in trade["entry_ids"] if entry_id in parent]
        for other in refs[1:]:
            union(refs[0], other)

    members: dict[str, list[dict]] = {}
    for buy in buys:
        members.setdefault(find(buy["id"]), []).append(buy)
    sells_by_root: dict[str, list[dict]] = {}
    for trade in trades:
        if trade["side"] != "sell":
            continue
        refs = [entry_id for entry_id in trade["entry_ids"] if entry_id in parent]
        if not refs:
            continue
        sells_by_root.setdefault(find(refs[0]), []).append(trade)

    closed: list[dict] = []
    open_buys: list[dict] = []
    incomplete_open = 0
    for root, group in members.items():
        sells = sorted(sells_by_root.get(root, []), key=lambda item: (item["trade_date"], item["id"]))
        known = all(buy["shares"] is not None for buy in group) and all(
            sell["shares"] is not None for sell in sells
        )
        if not known:
            open_buys.extend(group)
            incomplete_open += 1
            continue
        bought = sum(buy["shares"] for buy in group)
        sold = sum(sell["shares"] for sell in sells)
        if sold != bought:
            open_buys.extend(group)
            continue
        buy_cost = sum(buy["price"] * Decimal(buy["shares"]) for buy in group)
        buy_fees = sum(
            (buy["fees"][key] or Decimal(0)) for buy in group for key in FEE_KEYS
        )
        sell_cash = sum(sell["price"] * Decimal(sell["shares"]) for sell in sells)
        fees_full = all(
            sell["fees"][key] is not None for sell in sells for key in FEE_KEYS
        ) and all(buy["fees"][key] is not None for buy in group for key in FEE_KEYS)
        sell_fees = sum(
            (sell["fees"][key] or Decimal(0)) for sell in sells for key in FEE_KEYS
        )
        weighted_exit = sell_cash / Decimal(bought)
        gross = (sell_cash - buy_cost) / buy_cost
        net = None
        if fees_full:
            net = (sell_cash - sell_fees - buy_cost - buy_fees) / (buy_cost + buy_fees)
        first_buy = min(group, key=lambda item: (item["trade_date"], item["id"]))
        last_sell = sells[-1]["trade_date"]
        holding = (parse_date(last_sell, "sell_date") - parse_date(first_buy["trade_date"], "buy_date")).days
        closed.append(
            {
                "symbol": first_buy["symbol"],
                "name": first_buy["name"],
                "buy_date": first_buy["trade_date"],
                "sell_date": last_sell,
                "holding_days": holding,
                "gross": gross,
                "net": net,
                "fees_complete": fees_full,
                "weighted_exit": weighted_exit,
            }
        )
    closed.sort(key=lambda item: (item["sell_date"], item["symbol"]))
    return closed, open_buys, incomplete_open


def stats(closed: list[dict], open_buys: list[dict], incomplete_open: int) -> dict:
    count = len(closed)
    payload = {
        "closed": count,
        "open": len(open_buys),
        "incomplete_open": incomplete_open,
        "wins": 0,
        "win_rate": None,
        "avg_gross": None,
        "median_gross": None,
        "avg_holding": None,
        "best": None,
        "worst": None,
    }
    if count == 0:
        return payload
    grosses = [item["gross"] for item in closed]
    wins = sum(1 for value in grosses if value > 0)
    ordered = sorted(grosses)
    middle = count // 2
    median = ordered[middle] if count % 2 else (ordered[middle - 1] + ordered[middle]) / 2
    payload["wins"] = wins
    payload["win_rate"] = Decimal(wins) / Decimal(count)
    payload["avg_gross"] = sum(grosses) / Decimal(count)
    payload["median_gross"] = median
    payload["avg_holding"] = Decimal(sum(item["holding_days"] for item in closed)) / Decimal(count)
    payload["best"] = min(closed, key=lambda item: (-item["gross"], item["sell_date"], item["symbol"]))
    payload["worst"] = min(closed, key=lambda item: (item["gross"], item["sell_date"], item["symbol"]))
    return payload


def escape_note(note: str) -> str:
    text = note.replace("|", "\\|").replace("\n", " ").strip()
    return text if text else "—"


def public_trade_items(trades: list[dict], month: str | None) -> list[dict]:
    rows = []
    for trade in sorted(trades, key=lambda item: (item["trade_date"], item["id"])):
        if month and not trade["trade_date"].startswith(month):
            continue
        rows.append(
            {
                "date": trade["trade_date"],
                "symbol": trade["symbol"],
                "name": trade["name"],
                "side": trade["side"],
                "price": trade["price"],
                "weight": trade["weight"],
                "note": trade["note"],
            }
        )
    return rows


def render_markdown(trades: list[dict], month: str | None) -> str:
    closed, open_buys, incomplete_open = build_round_trips(trades)
    if month:
        closed = [item for item in closed if item["sell_date"].startswith(month)]
        open_buys = [item for item in open_buys if item["trade_date"].startswith(month)]
    summary = stats(closed, open_buys, incomplete_open)

    headers = "| 日期 | 代码 | 名称 | 方向 | 成交价（元） | 仓位权重 | 备注 |\n| --- | --- | --- | --- | --- | --- | --- |"
    for label in AMOUNT_LABELS:
        assert label not in headers, "内部错误：公开表头出现了私有字段"

    trade_rows = public_trade_items(trades, month)
    lines = ["## 逐笔", "", headers]
    for item in trade_rows:
        lines.append(
            "| {date} | {symbol} | {name} | {side} | {price} | {weight}% | {note} |".format(
                date=item["date"],
                symbol=item["symbol"],
                name=item["name"].replace("|", "\\|"),
                side=SIDES[item["side"]],
                price=money(item["price"]),
                weight=item["weight"],
                note=escape_note(item["note"]),
            )
        )
    if not trade_rows:
        lines.append("| — | 尚无记录 | — | — | — | — | — |")

    lines.extend(
        [
            "",
            "## 已平回合",
            "",
            "| 标的 | 买入日 | 卖出日 | 持有（自然日） | 毛收益 | 净收益 |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    )
    if not closed:
        lines.append("| — | 尚无已平回合 | — | — | — | — |")
    for item in closed:
        net_text = percent_text(item["net"]) if item["net"] is not None else "—（检查不完整）"
        name = item["name"].replace("|", "\\|")
        lines.append(
            f"| {item['symbol']} {name} | {item['buy_date']} | {item['sell_date']} "
            f"| {item['holding_days']} | {signed_percent_text(item['gross'])} | {net_text} |"
        )

    lines.extend(["", "## 汇总", ""])
    lines.append(f"- 已平回合：{summary['closed']}")
    lines.append(f"- 未平笔数：{summary['open']}")
    if summary["incomplete_open"]:
        lines.append(f"- 未平中有 {summary['incomplete_open']} 笔缺规模，未计入收益（检查不完整）")
    if summary["closed"] == 0:
        lines.extend(
            [
                "- 胜率：样本不足，不计算",
                "- 平均毛收益：样本不足，不计算",
                "- 中位毛收益：样本不足，不计算",
                "- 最好回合：样本不足，不计算",
                "- 最差回合：样本不足，不计算",
                "- 平均持有：样本不足，不计算",
            ]
        )
    else:
        lines.append(
            f"- 胜率：{percent_text(summary['win_rate'])}（{summary['wins']}/{summary['closed']}）"
        )
        lines.append(f"- 平均毛收益：{signed_percent_text(summary['avg_gross'])}")
        lines.append(f"- 中位毛收益：{signed_percent_text(summary['median_gross'])}")
        best = summary["best"]
        worst = summary["worst"]
        lines.append(
            f"- 最好回合：{best['symbol']} {best['name']} {signed_percent_text(best['gross'])}（{best['sell_date']}）"
        )
        lines.append(
            f"- 最差回合：{worst['symbol']} {worst['name']} {signed_percent_text(worst['gross'])}（{worst['sell_date']}）"
        )
        lines.append(f"- 平均持有：{format(summary['avg_holding'].quantize(Decimal('0.1'), rounding=ROUND_HALF_UP), 'f')} 自然日")

    lines.extend(
        [
            "",
            "> 毛收益未扣费；净收益在费用三项齐全时才计，缺一项留空并标「检查不完整」。",
            "> 持有天数为自然日，不是交易日。样本小时胜率不是优势，通过本页也不表示交易方法有效。",
        ]
    )
    return "\n".join(lines)


def public_payload(trades: list[dict], month: str | None) -> dict:
    closed, open_buys, incomplete_open = build_round_trips(trades)
    if month:
        closed = [item for item in closed if item["sell_date"].startswith(month)]
        open_buys = [item for item in open_buys if item["trade_date"].startswith(month)]
    summary = stats(closed, open_buys, incomplete_open)
    return {
        "ok": True,
        "validates_trading_performance": False,
        "month": month,
        "trades": [
            {
                "date": item["date"],
                "symbol": item["symbol"],
                "name": item["name"],
                "side": item["side"],
                "price": money(item["price"]),
                "weight": item["weight"],
                "note": item["note"],
            }
            for item in public_trade_items(trades, month)
        ],
        "round_trips": [
            {
                "symbol": item["symbol"],
                "name": item["name"],
                "buy_date": item["buy_date"],
                "sell_date": item["sell_date"],
                "holding_days": item["holding_days"],
                "gross_percent": percent_1(item["gross"]),
                "net_percent": None if item["net"] is None else percent_1(item["net"]),
            }
            for item in closed
        ],
        "stats": {
            "closed": summary["closed"],
            "open": summary["open"],
            "incomplete_open": summary["incomplete_open"],
            "wins": summary["wins"],
            "win_rate_percent": None if summary["win_rate"] is None else percent_1(summary["win_rate"]),
            "avg_gross_percent": None if summary["avg_gross"] is None else percent_1(summary["avg_gross"]),
            "median_gross_percent": None if summary["median_gross"] is None else percent_1(summary["median_gross"]),
            "avg_holding_days": None
            if summary["avg_holding"] is None
            else format(summary["avg_holding"].quantize(Decimal("0.1"), rounding=ROUND_HALF_UP), "f"),
        },
    }


def decimal_out(number: Decimal) -> int | str:
    if number == number.to_integral_value():
        return int(number)
    return format(number, "f")


def serialize_ledger(ledger: dict) -> str:
    trades = []
    for trade in ledger["trades"]:
        row = {
            "id": trade["id"],
            "symbol": trade["symbol"],
            "name": trade["name"],
            "side": trade["side"],
            "trade_date": trade["trade_date"],
            "price": decimal_out(trade["price"]),
            "weight": trade["weight"],
        }
        if trade["shares"] is not None:
            row["shares"] = trade["shares"]
        for key in ("strategy", "grain", "publish_size", "replaces", "review"):
            if trade[key] is not None:
                row[key] = trade[key]
        if trade["amount"] is not None:
            row["amount"] = str(trade["amount"])
        if trade["allocation"]:
            row["allocation"] = trade["allocation"]
        elif trade["entry_ids"]:
            if len(trade["entry_ids"]) == 1:
                row["entry_id"] = trade["entry_ids"][0]
            else:
                row["entry_ids"] = list(trade["entry_ids"])
        if any(value is not None for value in trade["fees"].values()):
            row["fees"] = {key: None if value is None else decimal_out(value) for key, value in trade["fees"].items()}
        if trade["note"]:
            row["note"] = trade["note"]
        trades.append(row)
    document = {
        "schema": SCHEMA,
        "timezone": ledger["timezone"],
        "synthetic": ledger["synthetic"],
        "trades": trades,
    }
    if ledger.get("replaced_summaries"):
        document["replaced_summaries"] = ledger["replaced_summaries"]
    return json.dumps(document, ensure_ascii=False, indent=2, default=decimal_out) + "\n"


def write_ledger(path: Path, ledger: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(serialize_ledger(ledger), encoding="utf-8")
    os.replace(temporary, path)


def new_ledger() -> dict:
    return {"schema": SCHEMA, "timezone": DEFAULT_TIMEZONE, "synthetic": False, "trades": []}


def read_ledger(path: Path) -> dict:
    if not path.exists():
        raise InputError([f"账本不存在：{path}。先用 add 创建，或核对路径"])
    return load_ledger(path.read_text(encoding="utf-8"))


def trade_from_args(args) -> dict:
    raw: dict = {
        "id": args.id,
        "symbol": args.symbol,
        "name": args.name,
        "side": args.side,
        "trade_date": args.date,
        "price": args.price,
        "weight": args.weight,
        "strategy": args.strategy or ("short" if args.weight is not None else "pending"),
        "publish_size": args.publish_size,
        "grain": args.grain,
        "amount": args.amount,
    }
    if args.shares is not None:
        raw["shares"] = args.shares
    if args.entry:
        if len(args.entry) == 1:
            raw["entry_id"] = args.entry[0]
        else:
            raw["entry_ids"] = list(args.entry)
    fees = {}
    if args.commission is not None:
        fees["commission"] = args.commission
    if args.stamp_duty is not None:
        fees["stamp_duty"] = args.stamp_duty
    if args.transfer_fee is not None:
        fees["transfer_fee"] = args.transfer_fee
    if fees:
        raw["fees"] = fees
    if args.note:
        raw["note"] = args.note
    return raw


def command_add(args) -> int:
    path = Path(args.ledger)
    try:
        if path.exists():
            document = parse_document(path.read_text(encoding="utf-8"))
            if not isinstance(document, dict) or document.get("schema") != SCHEMA:
                raise InputError([f"账本 schema 必须是 {SCHEMA}"])
            document.setdefault("timezone", DEFAULT_TIMEZONE)
            document.setdefault("synthetic", False)
            document.setdefault("trades", [])
        else:
            document = new_ledger()
        if any(t["id"] == args.id for t in document.get("replaced_summaries", [])):
            raise InputError(["该编号汇总已替换，拒绝重复导入"])
        candidate = trade_from_args(args)
        key = ("trade_date", "symbol", "side")
        for prior in document["trades"]:
            if all(prior[k] == candidate[k] for k in key) and (
                prior.get("grain") == "summary" or candidate["grain"] == "summary"
            ):
                raise InputError(["该日该证券同方向已有记录，请核对汇总或用 replace 导入明细"])
        document["trades"].append(candidate)
        ledger = validate_document(document)
        trade = ledger["trades"][-1]
        name = trade["name"].replace("|", "\\|")
        row = (
            f"| {trade['trade_date']} | {trade['symbol']} | {name} "
            f"| {SIDES[trade['side']]} | {money(trade['price'])} | {trade['weight']}% | {escape_note(trade['note'])} |"
        )
        if args.dry_run:
            print("试运行：未写入。")
        else:
            write_ledger(path, ledger)
            print(f"已写入 {path}：{trade['id']}")
        print(row.replace("None%", "—"))
        print(f"下一步：python3 scripts/live_log.py report --ledger {path} --month {trade['trade_date'][:7]}")
        return 0
    except InputError as exc:
        for error in exc.errors:
            print(f"拒绝写入：{error}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"拒绝写入：{exc}", file=sys.stderr)
        return 2


def turnover(trade):
    if trade["amount"] is not None:
        return trade["amount"]
    if trade["shares"] is not None:
        return trade["price"] * trade["shares"]
    return None


def allocation_label(trade, buys):
    if trade["allocation"]:
        return "／".join(dict.fromkeys(STRATEGIES[buys[key]["strategy"]] for key in trade["allocation"]))
    return STRATEGIES[trade["strategy"]]


STRATEGIES = {"short": "短线", "long": "中长线", "pending": "待分类"}


def monthly_payload(trades, month):
    if month:
        trades = [t for t in trades if t["trade_date"][:7] <= month]
    buys = {t["id"]: t for t in trades if t["side"] == "buy"}
    rows = []
    totals = {side: {"amount": Decimal(0), "covered": 0, "count": 0} for side in SIDES}
    groups = {"short": [], "long": []}
    realized = {"short": Decimal(0), "long": Decimal(0)}
    allocated_counts = {"short": 0, "long": 0}
    for trade in sorted(trades, key=lambda t: (t["trade_date"], t["id"])):
        strategy = trade["strategy"]
        selected = not month or trade["trade_date"].startswith(month)
        if trade["allocation"]:
            for ref, qty in trade["allocation"].items():
                buy = buys[ref]
                group = buy["strategy"]
                fraction = Decimal(qty) / trade["shares"]
                fees = {k: None if v is None else v * fraction for k, v in trade["fees"].items()}
                groups[group].append(dict(trade, shares=qty, entry_ids=[ref], fees=fees,
                                          price=turnover(trade) / trade["shares"]))
                if selected:
                    realized[group] += (turnover(trade) / trade["shares"] - turnover(buy) / buy["shares"]) * qty
                    allocated_counts[group] += 1
        elif strategy in groups and (trade["side"] == "buy" or trade["entry_ids"]):
            item = trade
            if trade["amount"] is not None and trade["shares"]:
                item = dict(trade, price=trade["amount"] / trade["shares"])
            groups[strategy].append(item)
        if not selected:
            continue
        amount = turnover(trade) if trade["publish_size"] else None
        counter = totals[trade["side"]]
        counter["count"] += 1
        if amount is not None:
            counter["amount"] += amount
            counter["covered"] += 1
        rows.append(dict(date=trade["trade_date"], symbol=trade["symbol"], name=trade["name"],
                         side=trade["side"], price=money(trade["price"]), strategy=allocation_label(trade, buys),
                         grain="当日汇总" if trade["grain"] == "summary" else "逐笔",
                         pairing="待配对" if trade["side"] == "sell" and not trade["entry_ids"] else "",
                         shares=trade["shares"] if trade["publish_size"] else None,
                         amount=money(amount) if amount is not None else None,
                         weight=trade["weight"], note="；".join(filter(None, (trade["note"], "汇总待核" if trade["review"] else "")))))
    sections = {}
    for strategy, items in groups.items():
        if items and (not month or any(t["trade_date"].startswith(month) for t in items)):
            section = public_payload(items, month)
            sections[STRATEGIES[strategy]] = {key: section[key] for key in ("round_trips", "stats")}
            if allocated_counts[strategy] and all(t["publish_size"] for t in items):
                sections[STRATEGIES[strategy]]["allocated_gross_cny"] = money(realized[strategy])
    for counter in totals.values():
        counter["amount"] = money(counter["amount"]) if counter["covered"] else None
    short = sections.get("短线") or public_payload([], month)
    return dict(ok=True, validates_trading_performance=False, month=month, trades=rows,
                turnover=totals, strategies=sections, stats=short["stats"], round_trips=short["round_trips"])


def monthly_markdown(payload):
    lines = [f"# {payload['month'] or '全部'} 实盘记录", "", "口径见[实盘流水](README.md)。", "",
             "| 日期 | 代码 | 名称 | 策略 | 方向 | 来源 | 成交价（元） | 股数 | 成交额（元） | 策略权重 | 备注 |",
             "| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |"]
    for row in payload["trades"]:
        weight = "—" if row["weight"] is None else f"{row['weight']}%"
        cells = [row["date"], row["symbol"], row["name"], row["strategy"], SIDES[row["side"]],
                 row["grain"], row["price"], row["shares"], row["amount"], weight,
                 "；".join(filter(None, (row["note"], row["pairing"])))]
        lines.append("| " + " | ".join(escape_note(str(v)) if v is not None else "—" for v in cells) + " |")
    for side, counter in payload["turnover"].items():
        amount = counter["amount"] or ("0" if not counter["count"] else "—")
        lines.extend(["", f"{SIDES[side]}额（元） {amount}；公开金额覆盖 {counter['covered']}/{counter['count']} 行。"])
    for label, section in payload["strategies"].items():
        stats = section["stats"]
        lines.extend(["", f"## {label}策略统计", "",
                      "| 标的 | 买入日 | 卖出日 | 自然日 | 毛收益 | 净收益 |",
                      "| --- | --- | --- | ---: | ---: | ---: |"])
        for trip in section["round_trips"]:
            net = trip["net_percent"]
            lines.append(f"| {trip['symbol']} {escape_note(trip['name'])} | {trip['buy_date']} | {trip['sell_date']} | {trip['holding_days']} | {trip['gross_percent']}% | " +
                         (f"{net}% |" if net is not None else "—（检查不完整） |"))
        lines.extend(["", f"已平回合 {stats['closed']}；未平笔数 {stats['open']}。"])
        for title, key in [("胜率","win_rate_percent"),("平均毛收益","avg_gross_percent"),("中位毛收益","median_gross_percent")]:
            if stats[key] is not None:
                lines.append(f"- {title}：{stats[key]}%")
        if stats["closed"]:
            best = max(section["round_trips"], key=lambda r: Decimal(r["gross_percent"]))
            worst = min(section["round_trips"], key=lambda r: Decimal(r["gross_percent"]))
            lines.extend([f"- 最好回合：{best['symbol']}，{best['sell_date']}，{best['gross_percent']}%",
                          f"- 最差回合：{worst['symbol']}，{worst['sell_date']}，{worst['gross_percent']}%",
                          f"- 平均持有：{stats['avg_holding_days']} 自然日"])
        if "allocated_gross_cny" in section:
            lines.append(f"- 本期指定数量配对的已实现毛盈亏（元）：{section['allocated_gross_cny']}")
    lines.extend(
        [
            "",
            "> 毛收益未扣费；净收益在费用三项齐全时才计，缺一项留空并标「检查不完整」。",
            "> 持有天数为自然日，不是交易日。样本小时胜率不是优势，通过本页也不表示交易方法有效。",
        ]
    )
    return "\n".join(lines)


def command_update(args):
    path = Path(args.ledger)
    try:
        document = parse_document(path.read_text(encoding="utf8"))
        ledger = validate_document(document)
        rows = document["trades"]
        target = next((r for r in rows if r["id"] == args.id), None)
        if target is None:
            raise InputError(["找不到成交编号"])
        if args.command == "classify":
            target["strategy"] = args.strategy
        elif args.command == "pair":
            if target["side"] != "sell":
                raise InputError(["只能给卖出配对"])
            parts = {}
            for part in args.part:
                ref, sep, qty = part.partition("=")
                if not sep or ref in parts:
                    raise InputError(["买入编号重复或配对格式错误"])
                parts[ref] = integral(qty, "配对股数", 1)
            if target.get("allocation") and target["allocation"] != parts:
                raise InputError(["已有不同配对，请核对"])
            if target.get("entry_id") or target.get("entry_ids"):
                old_refs = target.get("entry_ids", [target.get("entry_id")])
                if set(old_refs) != set(parts):
                    raise InputError(["已有不同配对，请核对"])
            target.pop("entry_id", None)
            target.pop("entry_ids", None)
            buy_strategies = {t["strategy"] for t in ledger["trades"] if t["id"] in parts}
            if len(buy_strategies) > 1:
                target["strategy"] = "pending"
            elif len(buy_strategies) == 1:
                target["strategy"] = buy_strategies.pop()
            target["allocation"] = parts
        else:
            old = next(t for t in ledger["trades"] if t["id"] == args.id)
            details = parse_document(Path(args.details).read_text(encoding="utf8"))
            if old["grain"] != "summary" or not isinstance(details, list) or not details:
                raise InputError(["必须指定当日汇总及完整明细数组"])
            normalized = []
            for raw in details:
                if not isinstance(raw, dict):
                    raise InputError(["无效明细"])
                for k in ("trade_date","symbol","side","name","strategy","publish_size","note","weight"):
                    raw.setdefault(k, old[k])
                raw["replaces"] = old["id"]
                item = normalize_trade(raw, 0)
                if item["id"] == old["id"] or item["grain"] != "fill" or any(
                    item[k] != old[k] for k in ("trade_date","symbol","side")
                ) or item["shares"] is None:
                    raise InputError(["明细编号、日期、证券、方向或数量不符；汇总待核"])
                normalized.append(item)
            if sum(t["shares"] for t in normalized) != old["shares"] or sum(turnover(t) for t in normalized) != turnover(old):
                raise InputError(["明细数量或金额未核对一致；汇总待核"])
            if old["entry_ids"] or any(args.id in t["entry_ids"] for t in ledger["trades"]):
                raise InputError(["汇总已有买卖配对，须核对拆分后的配对；汇总待核"])
            document.setdefault("replaced_summaries", []).append(target.copy())
            rows[rows.index(target):rows.index(target)+1] = details
        write_ledger(path, validate_document(document))
        print("已更新", args.id)
        return 0
    except InputError as exc:
        if args.command == "replace" and "old" in locals() and old["grain"] == "summary":
            # Keep the original rows and source data if the proposed replacement fails.
            original = read_ledger(path)
            for item in original["trades"]:
                if item["id"] == args.id:
                    item["review"] = True
            write_ledger(path, original)
        print(f"拒绝写入：{exc}", file=sys.stderr)
        return 2
    except (OSError, ValueError) as exc:
        print(f"拒绝写入：{exc}", file=sys.stderr)
        return 2



def command_report(args) -> int:
    try:
        ledger = read_ledger(Path(args.ledger))
    except InputError as exc:
        payload = {"ok": False, "errors": exc.errors, "validates_trading_performance": False}
        if args.json or args.check:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            for error in exc.errors:
                print(f"拒绝输出：{error}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"拒绝输出：{exc}", file=sys.stderr)
        return 2
    if args.check:
        print(json.dumps({"ok": True, "errors": [], "validates_trading_performance": False}, ensure_ascii=False, indent=2))
        return 0
    if args.month and not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", args.month):
        print("月份格式应为 YYYY-MM", file=sys.stderr)
        return 2
    if args.month or any(t["strategy"] != "short" or t["allocation"] or t["grain"] != "fill" or not t["entry_ids"] and t["side"] == "sell" or t["publish_size"] for t in ledger["trades"]):
        payload = monthly_payload(ledger["trades"], args.month)
        print(json.dumps(payload, ensure_ascii=False, indent=2) if args.json else monthly_markdown(payload))
        return 0
    if args.json:
        print(json.dumps(public_payload(ledger["trades"], args.month), ensure_ascii=False, indent=2))
        return 0
    print(render_markdown(ledger["trades"], args.month))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="实盘成交账本：本地 JSON 追加与公开 Markdown 聚合。不是下单程序。")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="追加一笔已成交记录，整体校验通过才写入")
    add.add_argument("--ledger", required=True, help="本地账本路径，例如 private/live-log.json")
    add.add_argument("--id", required=True, help="唯一编号，例如 2026-11-18-300308-a")
    add.add_argument("--symbol", required=True, help="6 位代码，可带 .SH/.SZ/.BJ")
    add.add_argument("--name", required=True)
    add.add_argument("--side", required=True, choices=["buy", "sell"])
    add.add_argument("--date", required=True, help="成交日 YYYY-MM-DD")
    add.add_argument("--price", required=True, help="成交价")
    add.add_argument("--weight", help="策略子账户权重的整数百分比")
    add.add_argument("--shares", help="股数，仅存本地账本")
    add.add_argument("--commission", help="佣金，仅存本地账本")
    add.add_argument("--stamp-duty", dest="stamp_duty", help="印花税，仅存本地账本")
    add.add_argument("--transfer-fee", dest="transfer_fee", help="过户费，仅存本地账本")
    add.add_argument("--entry", action="append", help="卖出对应的买入编号，可重复给多笔")
    add.add_argument("--note", help="公开备注，不含股数、金额和费用明细")
    add.add_argument("--dry-run", action="store_true", help="只校验并预览，不写入")
    add.add_argument("--strategy", choices=["short","long","pending"])
    add.add_argument("--grain", choices=["fill","summary"], default="fill")
    add.add_argument("--amount", help="券商成交金额（元）")
    add.add_argument("--publish-size", action="store_true", help="公开该行数量和金额")
    add.set_defaults(func=command_add)

    report = sub.add_parser("report", help="输出公开逐笔、已平回合和汇总")
    report.add_argument("--ledger", required=True)
    report.add_argument("--month", help="按 YYYY-MM 过滤")
    report.add_argument("--check", action="store_true", help="只校验账本")
    report.add_argument("--json", action="store_true", help="输出 JSON")
    report.set_defaults(func=command_report)
    for action in ("classify", "pair", "replace"):
        cmd = sub.add_parser(action)
        cmd.add_argument("--ledger", required=True)
        cmd.add_argument("--id", required=True)
        if action == "classify":
            cmd.add_argument("--strategy", required=True, choices=["short","long","pending"])
        elif action == "pair":
            cmd.add_argument("--part", required=True, action="append", metavar="BUY_ID=SHARES")
        else:
            cmd.add_argument("--details", required=True, help="本地逐笔 JSON 数组")
        cmd.set_defaults(func=command_update)
    return parser


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in {"add", "report", "classify", "pair", "replace", "-h", "--help"}:
        argv = ["report", *argv]
    args = build_parser().parse_args(argv)
    if args.command == "report":
        return args.func(args)
    lock = Path(str(args.ledger) + ".lock")
    lock.parent.mkdir(parents=True, exist_ok=True)
    try:
        handle = lock.open("x")
    except FileExistsError:
        print("账本正被写入，请稍后重试", file=sys.stderr)
        return 2
    try:
        with handle:
            return args.func(args)
    finally:
        lock.unlink()


if __name__ == "__main__":
    sys.exit(main())
