"""Command line: python -m splitter.cli <total> <person> [<person> ...]"""
import argparse
import sys

from .core import split_equal


def main():
    parser = argparse.ArgumentParser(description="Split a bill equally.")
    parser.add_argument("total", type=float, help="bill amount, e.g. 1200")
    parser.add_argument("people", nargs="+", help="names of the people sharing the bill")
    args = parser.parse_args()

    # Filter out accidental empty strings (e.g., "")
    valid_people = [p.strip() for p in args.people if p.strip()]

    try:
        shares = split_equal(args.total, valid_people)
        for person, share in shares.items():
            print(f"{person:<10} pays {share:>10.2f}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
