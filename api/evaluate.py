"""Vercel Python function for the predefined EvalOps cases."""
import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlsplit
from demo import run_demo

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        params = parse_qs(urlsplit(self.path).query)
        try:
            values = params.get('case', [])
            if len(values) != 1:
                raise ValueError('Choose one predefined case')
            body = json.dumps(run_demo(values[0])).encode()
            status = 200
        except ValueError as error:
            body = json.dumps({'error': str(error)}).encode()
            status = 400
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(body)
