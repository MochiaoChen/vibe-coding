"""Local Wiki preview and optional prompt laboratory, loopback only."""
from pathlib import Path
from http.server import ThreadingHTTPServer
import sys
import webbrowser
from lab_server import Handler,Lab

ROOT = Path(__file__).resolve().parent.parent/'wiki'
FILES = {'/'+p:'text/html; charset=utf-8' for p in (
    'index.html','browserlab.html','keys.html','files.html','desk.html','sampling.html','score.html','spec.html','layout.html','context.html','average.html','dispatch.html','ferry.html','economics.html','metrics.html','calendar.html','replay.html','interval.html')}
FILES.update({'/blank.xlsx':'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet','/notice.txt':'text/plain; charset=utf-8','/judge.zip':'application/zip','/start.zip':'application/zip','/trials.zip':'application/zip','/week.xlsx':'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet','/practice.zip':'application/zip','/local-lab.zip':'application/zip','/guide.md':'text/markdown; charset=utf-8'})

class Wiki(Handler):
    def do_GET(self):
        if self.one('Host') != self.server.host:
            return self.send_error(403)
        if self.path=='/prompt.html':
            return super().do_GET()
        page='/index.html' if self.path=='/' else self.path
        if page not in FILES:
            return self.send_error(404)
        data=(ROOT/page[1:]).read_bytes()
        self.send_response(200)
        self.send_header('Content-Type',FILES[page])
        self.send_header('Content-Length',str(len(data)))
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Security-Policy',"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; frame-ancestors 'none'; form-action 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(data)

if __name__=='__main__':
    port=int(sys.argv[sys.argv.index('--port')+1]) if '--port' in sys.argv else 0
    with Lab(port=port) as app:
        app.RequestHandlerClass=Wiki
        url='http://'+app.host+'/'
        print(url, '按 Ctrl+C 关闭预览。仅在实验室确认发送后才会调用模型。',flush=True)
        if '--headless' not in sys.argv:
            webbrowser.open(url)
        try:
            app.serve_forever()
        except KeyboardInterrupt:
            pass
