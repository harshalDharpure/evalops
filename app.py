"""Loopback-only evaluation demonstration."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from evaluator import evaluate
from demo import run_demo
from urllib.parse import parse_qs, urlsplit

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
        url = urlsplit(self.path)
        if url.path != '/api/evaluate':
            return self.reply(404, {'error': 'Not found'})
        values = parse_qs(url.query).get('case', [])
        try:
            if len(values) != 1:
                raise ValueError('Choose one predefined case')
            self.reply(200, run_demo(values[0]))
        except ValueError as error:
            self.reply(400, {'error': str(error)})

if __name__ == '__main__':
    print('EvalOps local demo: http://127.0.0.1:8002', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8002), Handler).serve_forever()
