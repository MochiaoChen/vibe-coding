"""第 44 章配套小实验。仅在脚本新建的临时目录里读写。"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
from threading import Barrier
import unittest

from loan import Conflict, Request, connect, handle, holder, initialize, ledger


A = Request("R1", "A", "借")
B = Request("R2", "B", "借")
BACK = Request("R3", "A", "还")


class LoanTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "loan.db"
        self.db = connect(self.path)
        self.addCleanup(self.db.close)
        initialize(self.db)

    def test_obsolete_screen(self):
        """反例。两个窗口各看一次旧值，再分别写，第二次覆盖第一次。"""
        with closing(connect(self.path)) as other:
            old_a, old_b = holder(self.db), holder(other)
            told = []
            for db, old, person in ((self.db, old_a, "A"), (other, old_b, "B")):
                if old is None:
                    db.execute("UPDATE inventory SET holder=? WHERE item='M1'", (person,))
                    told.append(person)
        self.assertEqual(told, ["A", "B"])
        self.assertEqual(holder(self.db), "B")

    def test_original_and_replayed_receipts(self):
        """借、拒绝、还、重放成功与拒绝，最后新借。"""
        steps = [
            (A, "借出成功", "A", 1),
            (B, "拒绝借出，已借", "A", 2),
            (BACK, "归还成功", None, 3),
            (A, "借出成功", None, 3),
            (B, "拒绝借出，已借", None, 3),
            (Request("R4", "B", "借"), "借出成功", "B", 4),
            (BACK, "归还成功", "B", 4),
        ]
        for req, result, who, count in steps:
            self.assertEqual(handle(self.db, req), result)
            self.assertEqual(holder(self.db), who)
            self.assertEqual(len(ledger(self.db)), count)
        self.assertEqual([r[0] for r in ledger(self.db)], ["R1", "R2", "R3", "R4"])

    def test_wrong_return(self):
        """在库不能还，已经借到的人不能再借，其他人不能代还。"""
        self.assertEqual(handle(self.db, BACK), "拒绝归还，在库")
        self.assertEqual(handle(self.db, A), "借出成功")
        self.assertEqual(handle(self.db, Request("R5", "A", "借")), "拒绝借出，已借")
        self.assertEqual(handle(self.db, Request("R6", "B", "还")), "拒绝归还，借用人不符")
        self.assertEqual(holder(self.db), "A")
        self.assertEqual(len(ledger(self.db)), 4)

    def test_conflict(self):
        """同一号换人或换动作都冲突，原回执原样保留。"""
        handle(self.db, A)
        for req in [Request("R1", "B", "借"), Request("R1", "A", "还")]:
            with self.assertRaises(Conflict):
                handle(self.db, req)
        self.assertEqual(holder(self.db), "A")
        self.assertEqual(ledger(self.db), [("R1", "A", "借", "借出成功")])

    def test_reject_invalid_input(self):
        """不合练习格式的材料进不了办理函数。"""
        for bad in [("R1", "C", "借"), ("R2", "A", "预约"), ("", "B", "借")]:
            with self.assertRaises(ValueError):
                Request(*bad)
        self.assertEqual(ledger(self.db), [])

    def test_interrupted_before_commit(self):
        """库存改过但回执还没插入时，故意让数据库报错。"""
        self.db.execute("""
            CREATE TEMP TRIGGER fail_receipt BEFORE INSERT ON receipts
            BEGIN
                SELECT RAISE(ABORT, 'practice stop');
            END
        """)
        with self.assertRaisesRegex(sqlite3.IntegrityError, "practice stop"):
            handle(self.db, A)
        self.assertFalse(self.db.in_transaction)
        with closing(connect(self.path)) as reopened:
            self.assertIsNone(holder(reopened))
            self.assertEqual(ledger(reopened), [])
        self.db.execute("DROP TRIGGER fail_receipt")
        self.assertEqual(handle(self.db, A), "借出成功")
        self.assertEqual(holder(self.db), "A")

    def test_lost_reply(self):
        """忽略第一次已经提交的回答，关闭连接，重打开再问。"""
        with closing(connect(self.path)) as client:
            handle(client, A)
        with closing(connect(self.path)) as client:
            self.assertEqual(handle(client, A), "借出成功")
            self.assertEqual(holder(client), "A")
            self.assertEqual(ledger(client), [("R1", "A", "借", "借出成功")])

    def test_busy_is_not_a_refusal(self):
        """另一条连接占用写入机会。零等待报错不算业务拒绝。"""
        with closing(connect(self.path, timeout=0)) as second:
            self.db.execute("BEGIN IMMEDIATE")
            try:
                with self.assertRaises(sqlite3.OperationalError) as failure:
                    handle(second, B)
                if hasattr(failure.exception, "sqlite_errorcode"):
                    self.assertEqual(failure.exception.sqlite_errorcode, sqlite3.SQLITE_BUSY)
            finally:
                self.db.execute("ROLLBACK")
            self.assertEqual(ledger(second), [])
            self.assertIsNone(holder(second))
            self.assertEqual(handle(second, B), "借出成功")

    def race(self, left, right):
        ready = Barrier(2)

        def submit(req):
            with closing(connect(self.path)) as client:
                ready.wait(timeout=10)
                return handle(client, req)

        with ThreadPoolExecutor(max_workers=2) as pool:
            return list(pool.map(submit, [left, right]))

    def test_same_request_twice(self):
        """两个线程重送相同请求，两次看到成功，账上只有一行。"""
        self.assertEqual(self.race(A, A), ["借出成功", "借出成功"])
        self.assertEqual(ledger(self.db), [("R1", "A", "借", "借出成功")])
        self.assertEqual(holder(self.db), "A")

    def test_two_members(self):
        """两人同时借，不预设 A、B 谁先成功。"""
        replies = self.race(A, B)
        self.assertCountEqual(replies, ["借出成功", "拒绝借出，已借"])
        winner = ("A", "B")[replies.index("借出成功")]
        self.assertEqual(holder(self.db), winner)
        rows = ledger(self.db)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0][1], winner)
        self.assertEqual([r[3] for r in rows], ["借出成功", "拒绝借出，已借"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
