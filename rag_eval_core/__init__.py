"""Document-level metrics for ranked results."""
import json
from statistics import mean


def identifier(value):
    if not isinstance(value, str) or not value.strip() or not value.isprintable():
        raise ValueError('expected a nonempty printable string ID')
    return value


def labels(values):
    if not isinstance(values, list) or not values:
        raise ValueError('relevant must be a nonempty list')
    result = set(map(identifier, values))
    if len(result) != len(values):
        raise ValueError('duplicate gold ID')
    return result


def rank_ids(results, k):
    if type(k) is not int or k < 1 or not isinstance(results, list):
        raise ValueError('expected a results list and positive integer k')
    ids = [identifier(x.get('id') if isinstance(x, dict) else x) for x in results]
    return list(dict.fromkeys(ids))[:k]


def score(relevant, results, k=5):
    gold = labels(relevant)
    hits = [i for i, doc in enumerate(rank_ids(results, k), 1) if doc in gold]
    return {'recall': len(hits) / len(gold), 'mrr': 1 / hits[0] if hits else 0.0}


def read_rows(path):
    with open(path, encoding='utf-8') as stream:
        rows = {}
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                if not isinstance(row, dict):
                    raise ValueError('expected object')
                key = identifier(row.get('id'))
                if key in rows:
                    raise ValueError('duplicate row ID')
                rows[key] = row
            except ValueError as exc:
                raise ValueError(f'{path}:{line_no}: {exc}') from exc
    if not rows:
        raise ValueError(f'{path}: empty input')
    return rows


def evaluate(gold, runs, k=5):
    if not gold or gold.keys() != runs.keys():
        raise ValueError('query IDs must match exactly and be nonempty')
    rows = [score(gold[q].get('relevant'), runs[q].get('results'), k) for q in sorted(gold)]
    return {'k': k, 'queries': len(rows), **{m: mean(row[m] for row in rows) for m in rows[0]}}
