"""Evaluate a JSON dataset from the command line."""
import argparse
import json
from pathlib import Path
from .engine import evaluate

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dataset', type=Path)
    parser.add_argument('--threshold', type=float, default=1.0)
    args = parser.parse_args()
    try:
        report = evaluate(json.loads(args.dataset.read_text(encoding='utf-8')), args.threshold)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report['release_allowed'] else 1)

