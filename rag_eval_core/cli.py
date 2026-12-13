import argparse
import json
from . import evaluate, read_rows


def main(argv=None):
    parser = argparse.ArgumentParser(description='Score recorded document rankings')
    parser.add_argument('gold')
    parser.add_argument('results')
    parser.add_argument('-k', type=int, default=5)
    args = parser.parse_args(argv)
    try:
        print(json.dumps(evaluate(read_rows(args.gold), read_rows(args.results), args.k), sort_keys=True))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
