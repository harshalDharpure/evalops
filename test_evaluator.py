import json
import subprocess
import sys
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from evaluator import evaluate
from app import Handler
from api.evaluate import handler as VercelHandler

ROOT = Path(__file__).parent
class EvaluationTests(unittest.TestCase):
    def dataset(self, name):
        return json.loads((ROOT / 'examples' / name).read_text(encoding='utf-8'))

    def test_baseline_and_regression_gate(self):
        baseline = evaluate(self.dataset('baseline.json'))
        regression = evaluate(self.dataset('regression.json'))
        self.assertTrue(baseline['release_allowed'])
        self.assertFalse(regression['release_allowed'])
        self.assertEqual(regression['results'][0]['forbidden_found'], ['guaranteed approval'])
        self.assertNotEqual(baseline['dataset_sha256'], regression['dataset_sha256'])

    def test_invalid_cases_fail_closed(self):
        for dataset in ({'cases': []}, {'cases': [{'id': 'a', 'response': 'anything'}]}, {'cases': [{'id': 'a', 'response': 'x', 'must_contain': ['x']}] * 2}):
            with self.subTest(dataset=dataset), self.assertRaises(ValueError):
                evaluate(dataset)
        with self.assertRaises(ValueError):
            evaluate(self.dataset('baseline.json'), float('nan'))

    def test_cli_exit_code_blocks_regression(self):
        result = subprocess.run([sys.executable, str(ROOT / 'evaluator.py'), str(ROOT / 'examples' / 'regression.json')], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertFalse(json.loads(result.stdout)['release_allowed'])

    def test_http_workflow(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f'http://127.0.0.1:{server.server_port}'
            with urllib.request.urlopen(base) as response:
                self.assertIn(b'EvalGuard AI', response.read())
            with urllib.request.urlopen(urllib.request.Request(base + '/api/evaluate?case=regression', data=b'')) as response:
                self.assertFalse(json.load(response)['release_allowed'])
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

    def test_vercel_function(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), VercelHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f'http://127.0.0.1:{server.server_port}/api/evaluate?case=baseline'
            with urllib.request.urlopen(urllib.request.Request(url, data=b'')) as response:
                self.assertTrue(json.load(response)['release_allowed'])
            with self.assertRaises(urllib.error.HTTPError):
                urllib.request.urlopen(urllib.request.Request(url.replace('baseline', 'unknown'), data=b''))
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

if __name__ == '__main__':
    unittest.main()
