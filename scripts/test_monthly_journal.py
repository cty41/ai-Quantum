"""Regression checks for the unified monthly journal (synthetic fills)."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import live_log


class JournalTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.path = self.root / "local.json"

    def run_cli(self, action, *args, status=0):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
            code = live_log.main([action, "--ledger", str(self.path), *args])
        self.assertEqual(code, status, stream.getvalue())
        return stream.getvalue()

    def add(self, key, side="buy", price="10", shares="100", date="2026-11-18", extra=(), status=0):
        return self.run_cli("add", "--id", key, "--date", date, "--symbol", "600000",
                            "--name", "合成标的", "--side", side, "--price", price,
                            "--shares", shares, "--publish-size", *extra, status=status)

    def report(self):
        return json.loads(self.run_cli("report", "--month", "2026-11", "--json"))

    def test_markdown_keeps_sample_caveats(self):
        self.add("b", extra=("--strategy", "short"))
        self.add("s", "sell", "11", "100", "2026-11-19", extra=("--strategy", "short", "--entry", "b"))
        text = self.run_cli("report", "--month", "2026-11")
        self.assertIn("毛收益未扣费；净收益在费用三项齐全时才计，缺一项留空并标「检查不完整」。", text)
        self.assertIn("持有天数为自然日，不是交易日。样本小时胜率不是优势，通过本页也不表示交易方法有效。", text)

    def test_pending_classification_and_replay(self):
        self.add("b")
        self.assertEqual(self.report()["trades"][0]["strategy"], "待分类")
        self.assertFalse(self.report()["strategies"])
        self.run_cli("classify", "--id", "b", "--strategy", "long")
        self.add("b", status=2)
        result = self.report()
        self.assertEqual(result, self.report())
        self.assertEqual(result["turnover"]["buy"]["amount"], "1000")
        self.assertEqual(len(result["trades"]), 1)
        self.assertEqual(result["trades"][0]["strategy"], "中长线")

    def test_cross_strategy_allocation(self):
        self.add("a", extra=("--strategy","short"))
        self.add("b", price="20", extra=("--strategy","long"))
        self.add("s", "sell", "30", "140", "2026-11-19")
        self.assertEqual(self.report()["trades"][-1]["pairing"], "待配对")
        self.run_cli("pair","--id","s","--part","a=50","--part","b=91",status=2)
        self.run_cli("pair","--id","s","--part","a=101","--part","b=39",status=2)
        self.run_cli("pair","--id","s","--part","a=40","--part","b=100")
        result = self.report()
        self.assertEqual(result["turnover"]["sell"]["amount"], "4200")
        self.assertEqual(result["strategies"]["短线"]["allocated_gross_cny"], "800")
        self.assertEqual(result["strategies"]["中长线"]["stats"]["closed"], 1)
        self.assertEqual(result["strategies"]["中长线"]["allocated_gross_cny"], "1000")
        self.assertEqual(len(result["trades"]), 3)

    def test_reconcile_and_keep_lineage(self):
        self.add("summary",extra=("--strategy","long","--grain","summary","--amount","1000"))
        part = self.root / "fills.json"
        parts = [dict(id="fill1",price="9",shares=50),dict(id="fill2",price="11",shares=50)]
        part.write_text(json.dumps(parts[:1]))
        command = ("replace","--id","summary","--details",str(part))
        self.run_cli(*command,status=2)
        self.assertIn("待核",self.report()["trades"][0]["note"])
        part.write_text(json.dumps(parts))
        self.run_cli(*command)
        self.assertEqual(self.report()["turnover"]["buy"]["amount"], "1000")
        self.assertEqual(len(self.report()["trades"]), 2)
        self.run_cli(*command,status=2)
        self.add("summary",status=2)
        data=json.loads(self.path.read_text("utf8"))
        self.assertEqual(data["replaced_summaries"][0]["id"],"summary")
        self.assertEqual([t["replaces"] for t in data["trades"]],["summary"]*2)


if __name__ == "__main__":
    unittest.main()
