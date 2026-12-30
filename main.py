"""Hide low nonzero count cells and one additional positive cell when a single hidden value could be inferred from a row total. Only independent rows are considered."""
import argparse
import json
import sys
from pathlib import Path



def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    result = []
    for row in data["rows"]:
        hide = {i for i, count in enumerate(row) if 0 < count < data["minimum"]}
        candidates = [(n, i) for i, n in enumerate(row) if n > 0 and i not in hide]
        if len(hide) == 1 and candidates:
            hide.add(min(candidates)[1])
        result.append([None if i in hide else n for i, n in enumerate(row)])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
