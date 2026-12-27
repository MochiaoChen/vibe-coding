"""Run the optional, single-user model experiment on loopback with Python 3.10+."""
import http.client
import json
from pathlib import Path
import re
import secrets
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = Path(__file__).with_name("prompt.html")
MAX_BODY = 24576
MAX_CHARS = 4000
MAX_OUTPUT = 1400
LIMIT = 12
HOSTS = {
    "deepseek": ("api.deepseek.com", "/chat/completions", "max_tokens"),
    "qwen": ("dashscope.aliyuncs.com", "/compatible-mode/v1/chat/completions", "max_tokens"),
    "kimi": ("api.moonshot.cn", "/v1/chat/completions", "max_completion_tokens"),
    "openai": ("api.openai.com", "/v1/chat/completions", "max_completion_tokens"),
}


class Notice(Exception):
    def __init__(self, status, message):
        self.status, self.message = status, message


def generate(provider, model, key, prompt):
    hostname, endpoint, limit = HOSTS[provider]
    params = {"model": model, "messages": [{"role": "user", "content": prompt}], limit: MAX_OUTPUT}
    if provider == "kimi" and model == "kimi-k3.1-pro":
        params["reasoning_effort"] = "low"
    if provider == "openai":
        params["store"] = False
    body = json.dumps(params, ensure_ascii=False).encode()
    conn = http.client.HTTPSConnection(hostname, timeout=55)
    try:
        conn.request("POST", endpoint, body=body, headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + key,
        })
        reply = conn.getresponse()
        if reply.status != 200:
            reasons = {
                400: "模型或请求参数不受支持，请确认模型支持 Chat Completions 和文本输入。",
                401: "API 密钥未通过验证。请检查厂商、密钥和服务地区是否匹配。",
                402: "账户可用余额不足，请查看厂商账单。",
                403: "当前项目没有权限。请检查项目、模型权限和服务可用地区。",
                404: "找不到该模型。请检查模型 ID 和项目权限。",
                429: "请求频率或可用额度受限。请先检查 API 用量与账单。",
            }
            raise Notice(502, reasons.get(reply.status, "厂商本次没有返回可用结果。"))
        data = json.loads(reply.read(1024 * 1024))
        choice = data["choices"][0]
        if choice.get("finish_reason") != "stop":
            raise Notice(502, "模型未完成回答，可能已达输出上限。本次不评分。")
        text = choice["message"]["content"]
        if (not isinstance(text, str) or not text.strip() or len(text) > 15000
                or key in text):
            raise Notice(502, "未取得可显示的完整文字。本次不评分。")
        text.encode()
        usage = data.get("usage") or {}
        count = usage.get("total_tokens")
        return {"text": text, "tokens": count if isinstance(count, int) else None}
    except TimeoutError:
        raise Notice(504, "等待超时。本次请求可能已计费，请先核对用量。") from None
    except (OSError, http.client.HTTPException, ValueError, TypeError, IndexError, KeyError, AttributeError, RecursionError):
        raise Notice(502, "无法连接服务或解析回答，请核对网络和模型设置。") from None
    finally:
        conn.close()


class Lab(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, port=0):
        self.ticket = secrets.token_urlsafe(32)
        self.lock = threading.Lock()
        self.used = 0
        self.last = -10
        page = PAGE.read_text(encoding="utf-8")
        self.html = page.replace("__LAB_TICKET__", self.ticket).encode()
        super().__init__(("127.0.0.1", port), Handler)
        self.host = "127.0.0.1:" + str(self.server_port)

    def get_request(self):
        socket, address = super().get_request()
        socket.settimeout(8)
        return socket, address

    def handle_error(self, request, client_address):
        pass


class Handler(BaseHTTPRequestHandler):
    server_version = "Lab"
    sys_version = ""

    def log_message(self, *args):
        pass

    def send_error(self, code, *args, **kwargs):
        self.reply(code, {"error": "不支持此请求。"})

    def reply(self, code, obj):
        html = isinstance(obj, bytes)
        payload = obj if html else json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", ("text/html" if html else "application/json") + "; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; "
                         "script-src 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'; "
                         "form-action 'none'; connect-src 'self'; img-src data:")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True
        if self.command != "HEAD":
            self.wfile.write(payload)

    def one(self, name):
        values = self.headers.get_all(name, [])
        return values[0] if len(values) == 1 else ""

    def do_GET(self):
        if self.one("Host") != self.server.host:
            return self.send_error(403)
        if self.path not in ("/", "/prompt.html"):
            return self.send_error(404)
        self.reply(200, self.server.html)

    def read_input(self):
        if self.path != "/api/generate":
            raise Notice(404, "接口不存在。")
        host = self.server.host
        if (self.one("Host") != host or self.one("Origin") != "http://" + host
                or self.one("X-Lab-Ticket") != self.server.ticket):
            raise Notice(403, "请在本机服务打开的页面操作，必要时重新载入。")
        if ("Transfer-Encoding" in self.headers or "Content-Encoding" in self.headers
                or self.one("Content-Type").lower() != "application/json"):
            raise Notice(415, "仅接受 JSON。")
        size = self.one("Content-Length")
        if not re.fullmatch(r"[0-9]{1,5}", size) or not 0 < int(size) <= MAX_BODY:
            raise Notice(413, "请求长度不合适。")
        try:
            raw = self.rfile.read(int(size))
            data = json.loads(raw.decode("utf-8"))
            if (len(raw) == int(size) and isinstance(data, dict)
                    and set(data) == {"model", "provider", "prompt", "key"}
                    and all(isinstance(v, str) for v in data.values())
                    and data["provider"] in HOSTS
                    and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._:-]{0,119}", data["model"])
                    and re.fullmatch(r"[!-~]{8,512}", data["key"])
                    and data["key"] not in data["prompt"] and data["key"] not in data["model"]
                    and data["prompt"].strip() and len(data["prompt"]) <= MAX_CHARS):
                data["prompt"].encode()
                return data
        except (UnicodeError, ValueError, RecursionError, OSError):
            pass
        raise Notice(400, "请检查厂商、模型 ID、密钥和提示词长度（最多 4000 字符）。")

    def do_POST(self):
        app = self.server
        try:
            data = self.read_input()
            if not app.lock.acquire(blocking=False):
                raise Notice(429, "已有请求正在处理，请等待。")
            try:
                if app.used >= LIMIT:
                    raise Notice(429, "本次启动已达 12 次请求上限，请先核对用量。")
                if time.monotonic() - app.last < 2:
                    raise Notice(429, "两次请求至少间隔两秒。")
                app.last = time.monotonic()
                app.used += 1
                result = generate(**data)
                result["remaining"] = LIMIT - app.used
            finally:
                app.lock.release()
            self.reply(200, result)
        except Notice as e:
            self.reply(e.status, {"error": e.message})


def main():
    print("只有在页面上填写密钥并确认发送才会调用 API。")
    with Lab() as app:
        url = "http://" + app.host + "/prompt.html"
        print(url, "  按 Ctrl+C 停止。", flush=True)
        try:
            webbrowser.open(url)
            app.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
