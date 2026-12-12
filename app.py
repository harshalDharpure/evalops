"""Loopback-only evaluation demonstration."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from evaluator import evaluate

ROOT = Path(__file__).resolve().parent
class Handler(BaseHTTPRequestHandler):
    def reply(self, status, value, mime='application/json; charset=utf-8'):
        body = value if isinstance(value, bytes) else json.dumps(value).encode()
        self.send_response(status)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/':
            return self.reply(200, (ROOT / 'index.html').read_bytes(), 'text/html; charset=utf-8')
        self.reply(404, {'error': 'Not found'})

    def do_POST(self):
        if self.path not in ('/api/baseline', '/api/regression'):
            return self.reply(404, {'error': 'Not found'})
        name = 'baseline.json' if self.path.endswith('baseline') else 'regression.json'
        data = json.loads((ROOT / 'examples' / name).read_text(encoding='utf-8'))
        self.reply(200, evaluate(data))

if __name__ == '__main__':
    print('EvalOps local demo: http://127.0.0.1:8002', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8002), Handler).serve_forever()
