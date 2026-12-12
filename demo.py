"""Load only the two bundled, bounded public demonstration datasets."""
import json
from pathlib import Path
from evaluator import evaluate

ROOT = Path(__file__).resolve().parent

def run_demo(name):
    if name not in ('baseline', 'regression'):
        raise ValueError('Unknown predefined case')
    data = json.loads((ROOT / 'examples' / (name + '.json')).read_text(encoding='utf-8'))
    return evaluate(data)
