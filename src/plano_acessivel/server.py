
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from .core import DEMO, result_for
from .web import PAGE

PORT = 11740

def _lang(query):
    lang = parse_qs(query).get("lang", ["en"])[0]
    return lang if lang in ("pt", "es") else "en"

class Handler(BaseHTTPRequestHandler):
    def _json(self, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/api/health":
            self._json({"ok": True, "agente": "ara1174", "porta": PORT})
        elif u.path == "/api/demo":
            self._json(result_for(DEMO, _lang(u.query)))
        else:
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
    def do_POST(self):
        u = urlparse(self.path)
        if u.path != "/api/plan":
            self.send_response(404); self.end_headers(); return
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
        except ValueError:
            self.send_response(400); self.end_headers(); return
        self._json(result_for(data, _lang(u.query)))
    def log_message(self, *args):
        pass

def serve():
    print("ARA 1174 on http://127.0.0.1:%d" % PORT)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
