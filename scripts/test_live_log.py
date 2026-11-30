#!/usr/bin/env python3
"""Contract tests for the live trade ledger and its public Markdown.

Passing does not validate trading performance.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from textwrap import dedent

import live_log


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "docs" / "examples" / "live-log" / "synthetic-ledger.json"


def trade(**overrides) -> dict:
    base = {
        "id": "t-1",
        "symbol": "300308",
        "name": "合成标的",
        "side": "buy",
        "trade_date": "2026-11-18",
        "price": "10",
        "weight": 20,
        "shares": 100,
    }
    base.update(overrides)
    return base


def ledger(trades: list[dict]) -> dict:
    return {"schema": live_log.SCHEMA, "timezone": "Asia/Shanghai", "synthetic": True, "trades": trades}


def validated(trades: list[dict]) -> dict:
    return live_log.validate_document(ledger(trades))


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "live_log.py"), *args],
        check=False,
        capture_output=True,
        text=True,
    )


class GoldenOutputTests(unittest.TestCase):
    def test_synthetic_ledger_matches_golden_markdown(self) -> None:
        expected = dedent(
            """\
            ## 逐笔

            | 日期 | 代码 | 名称 | 方向 | 成交价（元） | 仓位权重 | 备注 |
            | --- | --- | --- | --- | --- | --- | --- |
            | 2026-11-18 | 300308 | 中际旭创 | 买入 | 100 | 30% | 合成例：首次建仓 |
            | 2026-11-20 | 300308 | 中际旭创 | 卖出 | 110 | 30% | 合成例：清仓 |
            | 2026-11-25 | 600000 | 浦发银行 | 买入 | 10 | 20% | 合成例：试探仓 |
            | 2026-11-26 | 600000 | 浦发银行 | 卖出 | 9 | 20% | 合成例：止损 |

            ## 已平回合

            | 标的 | 买入日 | 卖出日 | 持有（自然日） | 毛收益 | 净收益 |
            | --- | --- | --- | --- | --- | --- |
            | 300308 中际旭创 | 2026-11-18 | 2026-11-20 | 2 | +10.0% | 9.7% |
            | 600000 浦发银行 | 2026-11-25 | 2026-11-26 | 1 | -10.0% | -10.1% |

            ## 汇总

            - 已平回合：2
            - 未平笔数：0
            - 胜率：50.0%（1/2）
            - 平均毛收益：0.0%
            - 中位毛收益：0.0%
            - 最好回合：300308 中际旭创 +10.0%（2026-11-20）
            - 最差回合：600000 浦发银行 -10.0%（2026-11-26）
            - 平均持有：1.5 自然日

            > 毛收益未扣费；净收益在费用三项齐全时才计，缺一项留空并标「检查不完整」。
            > 持有天数为自然日，不是交易日。样本小时胜率不是优势，通过本页也不表示交易方法有效。
            """
        )
        result = run_cli("report", "--ledger", str(EXAMPLE))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), expected.strip())

    def test_public_output_has_no_private_fields(self) -> None:
        result = run_cli("report", "--ledger", str(EXAMPLE))
        self.assertEqual(result.returncode, 0, result.stderr)
        for forbidden in ("股数", "佣金", "印花税", "过户费", "shares", "fees", "1000", "2000"):
            self.assertNotIn(forbidden, result.stdout)

    def test_json_payload_has_no_private_fields(self) -> None:
        result = run_cli("report", "--ledger", str(EXAMPLE), "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertFalse(payload["validates_trading_performance"])
        self.assertEqual(payload["stats"]["closed"], 2)
        self.assertEqual(payload["stats"]["win_rate_percent"], "50.0")
        self.assertNotIn("shares", result.stdout)
        self.assertNotIn("fees", result.stdout)


class RoundTripTests(unittest.TestCase):
    def test_partial_exits_use_weighted_price_and_stay_open(self) -> None:
        document = validated(
            [
                trade(id="b", shares=100, price="10"),
                trade(
                    id="s1", side="sell", entry_id="b", trade_date="2026-11-19", price="12",
                    shares=40, name="合成标的",
                ),
                trade(
                    id="s2", side="sell", entry_id="b", trade_date="2026-11-21", price="9",
                    shares=60, name="合成标的",
                ),
            ]
        )
        closed, open_buys, incomplete = live_log.build_round_trips(document["trades"])
        self.assertEqual(len(closed), 1)
        self.assertEqual(closed[0]["weighted_exit"], Decimal("10.2"))
        self.assertEqual(live_log.percent_1(closed[0]["gross"]), "2.0")
        self.assertEqual(closed[0]["holding_days"], 3)
        self.assertEqual(open_buys, [])
        self.assertEqual(incomplete, 0)

    def test_remaining_shares_report_open(self) -> None:
        document = validated(
            [
                trade(id="b", shares=100),
                trade(id="s", side="sell", entry_id="b", trade_date="2026-11-19", shares=40),
            ]
        )
        closed, open_buys, incomplete = live_log.build_round_trips(document["trades"])
        self.assertEqual(closed, [])
        self.assertEqual(len(open_buys), 1)
        self.assertEqual(incomplete, 0)

    def test_missing_shares_mark_incomplete_open(self) -> None:
        document = validated(
            [
                trade(id="b", shares=None),
                trade(id="s", side="sell", entry_id="b", trade_date="2026-11-19", shares=None),
            ]
        )
        closed, open_buys, incomplete = live_log.build_round_trips(document["trades"])
        self.assertEqual(closed, [])
        self.assertEqual(len(open_buys), 1)
        self.assertEqual(incomplete, 1)
        text = live_log.render_markdown(document["trades"], None)
        self.assertIn("缺规模", text)
        self.assertIn("检查不完整", text)

    def test_incomplete_fees_leave_net_blank(self) -> None:
        document = validated(
            [
                trade(id="b", price="10", shares=100, fees={"commission": "5"}),
                trade(
                    id="s", side="sell", entry_id="b", trade_date="2026-11-19", price="11",
                    shares=100,
                    fees={"commission": "5", "stamp_duty": "1", "transfer_fee": "0"},
                ),
            ]
        )
        closed, _, _ = live_log.build_round_trips(document["trades"])
        self.assertIsNone(closed[0]["net"])
        self.assertEqual(live_log.percent_1(closed[0]["gross"]), "10.0")
        text = live_log.render_markdown(document["trades"], None)
        self.assertIn("—（检查不完整）", text)

    def test_complete_fees_give_exact_net(self) -> None:
        document = validated(
            [
                trade(
                    id="b", price="10", shares=100,
                    fees={"commission": "1", "stamp_duty": "0", "transfer_fee": "0"},
                ),
                trade(
                    id="s", side="sell", entry_id="b", trade_date="2026-11-19", price="11",
                    shares=100,
                    fees={"commission": "1", "stamp_duty": "1", "transfer_fee": "0"},
                ),
            ]
        )
        closed, _, _ = live_log.build_round_trips(document["trades"])
        self.assertEqual(live_log.percent_1(closed[0]["net"]), "9.7")

    def test_open_only_ledger_reports_insufficient_sample(self) -> None:
        document = validated([trade(id="b")])
        text = live_log.render_markdown(document["trades"], None)
        self.assertIn("胜率：样本不足，不计算", text)
        self.assertNotIn("0.0%（0/0）", text)


class RejectionTests(unittest.TestCase):
    def assert_rejected(self, trades: list[dict], fragment: str) -> None:
        with self.assertRaises(live_log.InputError) as caught:
            validated(trades)
        self.assertIn(fragment, str(caught.exception))

    def test_same_day_sell_rejected_for_t_plus_one(self) -> None:
        self.assert_rejected(
            [
                trade(id="b", trade_date="2026-11-18"),
                trade(id="s", side="sell", entry_id="b", trade_date="2026-11-18"),
            ],
            "T+1",
        )

    def test_unknown_entry_rejected(self) -> None:
        self.assert_rejected(
            [trade(id="s", side="sell", entry_id="missing", trade_date="2026-11-19")],
            "不存在",
        )

    def test_oversell_rejected(self) -> None:
        self.assert_rejected(
            [
                trade(id="b", shares=100),
                trade(id="s", side="sell", entry_id="b", trade_date="2026-11-19", shares=101),
            ],
            "超过",
        )

    def test_symbol_mismatch_rejected(self) -> None:
        self.assert_rejected(
            [
                trade(id="b"),
                trade(id="s", side="sell", entry_id="b", trade_date="2026-11-19", symbol="600000"),
            ],
            "不一致",
        )

    def test_duplicate_id_rejected(self) -> None:
        self.assert_rejected([trade(id="b"), trade(id="b", side="buy")], "重复")

    def test_bad_dates_rejected(self) -> None:
        for bad in ("2026/11/28", "2026-13-01", "2026-11-31"):
            with self.subTest(bad=bad):
                with self.assertRaises(live_log.InputError):
                    validated([trade(trade_date=bad)])

    def test_weight_bounds_rejected(self) -> None:
        for bad in ("0", "101", "35.5"):
            with self.subTest(bad=bad):
                with self.assertRaises(live_log.InputError):
                    validated([trade(weight=bad)])

    def test_nan_and_infinity_rejected(self) -> None:
        for token in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(token=token):
                with self.assertRaises(live_log.InputError):
                    live_log.parse_document('{"price": %s}' % token)

    def test_wrong_schema_rejected(self) -> None:
        document = ledger([trade()])
        document["schema"] = "other"
        with self.assertRaises(live_log.InputError):
            live_log.validate_document(document)


class AddCommandTests(unittest.TestCase):
    def add_args(self, path: Path, *extra: str) -> list[str]:
        return [
            "add", "--ledger", str(path), "--id", "2026-11-18-300308-a",
            "--symbol", "300308", "--name", "合成标的", "--side", "buy",
            "--date", "2026-11-18", "--price", "100", "--weight", "30",
            "--shares", "1000", "--commission", "5", "--stamp-duty", "0",
            "--transfer-fee", "0.1", "--note", "合成", *extra,
        ]

    def test_add_creates_ledger_and_refuses_duplicate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "live-log.json"
            first = run_cli(*self.add_args(path))
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertTrue(path.exists())
            before = path.read_text(encoding="utf-8")
            second = run_cli(*self.add_args(path))
            self.assertEqual(second.returncode, 2)
            self.assertIn("重复", second.stderr)
            self.assertEqual(path.read_text(encoding="utf-8"), before)
            self.assertNotIn("1000", first.stdout)

    def test_dry_run_does_not_write(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "live-log.json"
            result = run_cli(*self.add_args(path, "--dry-run"))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("未写入", result.stdout)
            self.assertFalse(path.exists())

    def test_invalid_append_leaves_file_unchanged(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "live-log.json"
            self.assertEqual(run_cli(*self.add_args(path)).returncode, 0)
            before = path.read_text(encoding="utf-8")
            bad = self.add_args(path)
            bad[bad.index("--id") + 1] = "2026-11-18-300308-b"
            bad[bad.index("--date") + 1] = "not-a-date"
            result = run_cli(*bad)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(path.read_text(encoding="utf-8"), before)

    def test_check_on_invalid_ledger_exits_two(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "live-log.json"
            path.write_text("{not json", encoding="utf-8")
            result = run_cli("report", "--ledger", str(path), "--check")
            self.assertEqual(result.returncode, 2)
            self.assertIn("JSON", result.stdout)

    def test_check_on_valid_ledger_exits_zero(self) -> None:
        result = run_cli("report", "--ledger", str(EXAMPLE), "--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)["ok"])


class MultiBuySellTests(unittest.TestCase):
    def test_sell_covering_two_buys_closes_on_combined_cost(self) -> None:
        document = validated(
            [
                trade(id="b1", trade_date="2026-11-18", price="10", shares=100),
                trade(id="b2", trade_date="2026-11-19", price="20", shares=100),
                trade(
                    id="s", side="sell", entry_ids=["b1", "b2"], trade_date="2026-11-20",
                    price="18", shares=200,
                ),
            ]
        )
        closed, open_buys, incomplete = live_log.build_round_trips(document["trades"])
        self.assertEqual(len(closed), 1)
        self.assertEqual(closed[0]["weighted_exit"], Decimal("18"))
        self.assertEqual(live_log.percent_1(closed[0]["gross"]), "20.0")
        self.assertEqual(closed[0]["buy_date"], "2026-11-18")
        self.assertEqual(closed[0]["holding_days"], 2)
        self.assertEqual(open_buys, [])
        self.assertEqual(incomplete, 0)
        text = live_log.render_markdown(document["trades"], None)
        self.assertIn("| 300308 合成标的 | 2026-11-18 | 2026-11-20 | 2 | +20.0% |", text)

    def test_partial_group_exit_reports_every_buy_open(self) -> None:
        document = validated(
            [
                trade(id="b1", trade_date="2026-11-18", price="10", shares=100),
                trade(id="b2", trade_date="2026-11-19", price="20", shares=100),
                trade(
                    id="s", side="sell", entry_ids=["b1", "b2"], trade_date="2026-11-20",
                    price="18", shares=150,
                ),
            ]
        )
        closed, open_buys, _ = live_log.build_round_trips(document["trades"])
        self.assertEqual(closed, [])
        self.assertEqual(len(open_buys), 2)

    def test_group_oversell_rejected(self) -> None:
        with self.assertRaises(live_log.InputError) as caught:
            validated(
                [
                    trade(id="b1", trade_date="2026-11-18", price="10", shares=100),
                    trade(id="b2", trade_date="2026-11-19", price="20", shares=100),
                    trade(
                        id="s", side="sell", entry_ids=["b1", "b2"], trade_date="2026-11-20",
                        shares=201,
                    ),
                ]
            )
        self.assertIn("超过", str(caught.exception))

    def test_group_symbol_mismatch_rejected(self) -> None:
        with self.assertRaises(live_log.InputError) as caught:
            validated(
                [
                    trade(id="b1", trade_date="2026-11-18", price="10"),
                    trade(id="b2", trade_date="2026-11-19", price="20", symbol="600000"),
                    trade(
                        id="s", side="sell", entry_ids=["b1", "b2"], trade_date="2026-11-20",
                        shares=200,
                    ),
                ]
            )
        self.assertIn("不一致", str(caught.exception))

    def test_group_t_plus_one_checked_per_buy(self) -> None:
        with self.assertRaises(live_log.InputError) as caught:
            validated(
                [
                    trade(id="b1", trade_date="2026-11-18"),
                    trade(id="b2", trade_date="2026-11-20"),
                    trade(
                        id="s", side="sell", entry_ids=["b1", "b2"], trade_date="2026-11-20",
                        shares=200,
                    ),
                ]
            )
        self.assertIn("T+1", str(caught.exception))

    def test_both_entry_fields_rejected(self) -> None:
        with self.assertRaises(live_log.InputError):
            validated(
                [
                    trade(id="b1"),
                    trade(
                        id="s", side="sell", entry_id="b1", entry_ids=["b1"],
                        trade_date="2026-11-19", shares=100,
                    ),
                ]
            )


class MultiEntryCliTests(unittest.TestCase):
    def add(self, path: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return run_cli("add", "--ledger", str(path), *args)

    def buy(self, path: Path, trade_id: str, day: str, price: str) -> None:
        result = self.add(
            path, "--id", trade_id, "--symbol", "300308", "--name", "合成标的",
            "--side", "buy", "--date", day, "--price", price, "--weight", "20",
            "--shares", "100",
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_repeated_entry_writes_entry_ids(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "live-log.json"
            self.buy(path, "b1", "2026-11-18", "10")
            self.buy(path, "b2", "2026-11-19", "20")
            result = self.add(
                path, "--id", "s1", "--symbol", "300308", "--name", "合成标的",
                "--side", "sell", "--date", "2026-11-20", "--price", "18",
                "--weight", "20", "--shares", "200", "--entry", "b1", "--entry", "b2",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            document = json.loads(path.read_text(encoding="utf-8"))
            sell = document["trades"][-1]
            self.assertEqual(sell["entry_ids"], ["b1", "b2"])
            self.assertNotIn("entry_id", sell)
            report = run_cli("report", "--ledger", str(path), "--check")
            self.assertEqual(report.returncode, 0, report.stdout)

    def test_single_entry_still_writes_entry_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "live-log.json"
            self.buy(path, "b1", "2026-11-18", "10")
            result = self.add(
                path, "--id", "s1", "--symbol", "300308", "--name", "合成标的",
                "--side", "sell", "--date", "2026-11-19", "--price", "12",
                "--weight", "20", "--shares", "100", "--entry", "b1",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            document = json.loads(path.read_text(encoding="utf-8"))
            sell = document["trades"][-1]
            self.assertEqual(sell["entry_id"], "b1")
            self.assertNotIn("entry_ids", sell)


if __name__ == "__main__":
    unittest.main()
