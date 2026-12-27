"""第 44 章。运行时新建一份临时账本，结束时清理。仅演示 M1。"""
from contextlib import closing, contextmanager
from dataclasses import dataclass
from pathlib import Path
import re
import sqlite3
import tempfile


@dataclass(frozen=True)
class Request:
    number: str
    member: str
    action: str

    def __post_init__(self):
        if not isinstance(self.number, str) or not re.fullmatch(r'R[1-9][0-9]*', self.number):
            raise ValueError("练习号形如 R1、R2、R3")
        if self.member not in ("A", "B") or self.action not in ("借", "还"):
            raise ValueError("只接受 A、B 的借或还")


class Conflict(Exception):
    pass


def connect(path, timeout=10.0):
    options = ({"autocommit": True} if hasattr(sqlite3, "LEGACY_TRANSACTION_CONTROL")
               else {"isolation_level": None})
    return sqlite3.connect(path, timeout=timeout, **options)


@contextmanager
def writing(db):
    db.execute("BEGIN IMMEDIATE")
    try:
        yield
        db.execute("COMMIT")
    except BaseException:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise


def initialize(db):
    with writing(db):
        db.execute("""
            CREATE TABLE inventory (
                item TEXT NOT NULL PRIMARY KEY CHECK (item = 'M1'),
                holder TEXT CHECK (holder IS NULL OR holder IN ('A', 'B'))
            )
        """)
        db.execute("INSERT INTO inventory VALUES ('M1', NULL)")
        db.execute("""
            CREATE TABLE receipts (
                seq INTEGER PRIMARY KEY,
                number TEXT NOT NULL UNIQUE,
                member TEXT NOT NULL CHECK (member IN ('A', 'B')),
                action TEXT NOT NULL CHECK (action IN ('借', '还')),
                result TEXT NOT NULL
            )
        """)


def holder(db):
    return db.execute("SELECT holder FROM inventory WHERE item = 'M1'").fetchone()[0]


def ledger(db):
    return db.execute("""
        SELECT number, member, action, result FROM receipts ORDER BY seq
    """).fetchall()


def decide(before, request):
    if request.action == "借":
        if before is not None:
            return before, "拒绝借出，已借"
        return request.member, "借出成功"
    if before is None:
        return None, "拒绝归还，在库"
    if before != request.member:
        return before, "拒绝归还，借用人不符"
    return None, "归还成功"


def handle(db, request):
    with writing(db):
        prior = db.execute("""
            SELECT member, action, result FROM receipts WHERE number = ?
        """, (request.number,)).fetchone()
        if prior is not None:
            if prior[:2] != (request.member, request.action):
                raise Conflict(f"{request.number} 已用于另一项请求")
            return prior[2]

        before = holder(db)
        after, result = decide(before, request)
        if after != before:
            db.execute("UPDATE inventory SET holder = ? WHERE item = 'M1'", (after,))
        db.execute("""
            INSERT INTO receipts (number, member, action, result) VALUES (?, ?, ?, ?)
        """, (request.number, request.member, request.action, result))
        return result


def demo():
    requests = [
        Request("R1", "A", "借"),
        Request("R2", "B", "借"),
        Request("R3", "A", "还"),
        Request("R1", "A", "借"),
        Request("R4", "B", "借"),
    ]
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "microphone.db"
        with closing(connect(path)) as db:
            initialize(db)
            for req in requests:
                try:
                    result = handle(db, req)
                except Conflict:
                    result = "请求号冲突"
                person = holder(db)
                state = "在库" if person is None else f"已借给 {person}"
                print(req.number, req.member, req.action, "｜", result,
                      "｜ 现查 M1", state, "｜ 回执", len(ledger(db)), "条")
        print("\n关闭再打开同一账本，按写入次序读取回执")
        with closing(connect(path)) as db:
            for row in ledger(db):
                print(*row)


if __name__ == "__main__":
    demo()
