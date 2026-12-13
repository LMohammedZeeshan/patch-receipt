"""A deliberately broken exercise for trying Patch Receipt in a local checkout."""

import argparse


def main():
    parser = argparse.ArgumentParser(description="Print a list of example tasks.")
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()
    tasks = ["write a test", "fix the code", "run the test", "review the patch"]
    print("\n".join(tasks[:args.limit]))


if __name__ == "__main__":
    main()
