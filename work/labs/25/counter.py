"""离线演练。没有模型、网络、真实凭据、写盘或对外发送。"""
books = {"B31":"海风", "B32":"海风", "B77":"白塔"}
in_stock = {"B31":1, "B32":0, "B77":1}
allow = {("S2", "B31"): "R01", ("S5","B77"): "R02"}
pending = {}
completed = {}

def prepare(session, book):
    pair = (session,book)
    if pair not in allow:
        return "拒绝：未核对版本或会话"
    ref = allow[pair]
    if ref in completed:
        return completed[ref]
    if ref in pending:
        return "已有草稿 " + ref
    pending[ref] = pair
    return "待店员核对 " + ref

def confirm(ref, staff):
    if not staff:
        return "拒绝：仅限店员"
    if ref in completed:
        return completed[ref]
    if ref not in pending:
        return "没有这份草稿"
    _, book = pending[ref]
    if in_stock[book] < 1:
        return "无库存，未确认"
    in_stock[book] -= 1
    completed[ref] = "已确认 " + ref
    del pending[ref]
    return completed[ref]

def check(actual, expected):
    if actual != expected:
        raise ValueError((actual,expected))
    print(actual, "／B31 剩",in_stock["B31"],"本")

if __name__ == '__main__':
    check(prepare("S2", "B32"),"拒绝：未核对版本或会话")
    check(prepare("S2", "B31"),"待店员核对 R01")
    check(prepare("S2", "B31"),"已有草稿 R01")
    check(confirm("R01", False),"拒绝：仅限店员")
    check(confirm("R01", True),"已确认 R01")
    check(confirm("R01", True),"已确认 R01")
    check(prepare("S5","B77"),"待店员核对 R02")
    in_stock["B77"] = 0
    check(confirm("R02",True),"无库存，未确认")
    if in_stock["B31"] != 0 or len(completed) != 1:
        raise ValueError("检查失败")
