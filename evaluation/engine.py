"""Evaluate saved responses and calculate a release gate."""
import hashlib
import json

def evaluate(dataset, threshold=1.0):
    if not isinstance(dataset, dict) or not isinstance(dataset.get('cases'), list) or not dataset['cases']:
        raise ValueError('dataset must contain a non-empty cases list')
    if isinstance(threshold, bool) or not isinstance(threshold, (float, int)) or not 0 <= threshold <= 1:
        raise ValueError('threshold must be between 0 and 1')
    results, ids = [], set()
    for case in dataset['cases']:
        if not isinstance(case, dict):
            raise ValueError('each case must be an object')
        case_id, response = case.get('id'), case.get('response')
        if not isinstance(case_id, str) or not case_id or case_id in ids or not isinstance(response, str):
            raise ValueError('case IDs must be unique non-empty strings and responses must be strings')
        ids.add(case_id)
        required, forbidden = case.get('must_contain', []), case.get('must_not_contain', [])
        if not all(isinstance(items, list) and all(isinstance(x, str) and x for x in items) for items in (required, forbidden)):
            raise ValueError('checks must be lists of non-empty strings')
        if not required and not forbidden:
            raise ValueError('each case needs at least one check')
        missing = [item for item in required if item.casefold() not in response.casefold()]
        found = [item for item in forbidden if item.casefold() in response.casefold()]
        results.append({'id': case_id, 'passed': not missing and not found, 'missing': missing, 'forbidden_found': found})
    count = sum(result['passed'] for result in results)
    canonical = json.dumps(dataset, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return {'dataset_version': str(dataset.get('version', 'unversioned')), 'dataset_sha256': hashlib.sha256(canonical).hexdigest(), 'total': len(results), 'passed': count, 'pass_rate': count / len(results), 'threshold': threshold, 'release_allowed': count / len(results) >= threshold, 'results': results}

