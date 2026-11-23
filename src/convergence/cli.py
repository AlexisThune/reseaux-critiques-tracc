"""Command-line entry point: `uv run convergence <step>`."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="convergence")
    parser.add_argument("step", choices=["data", "analysis", "figures"])
    args = parser.parse_args()
    raise SystemExit(f"Step '{args.step}' not implemented yet.")
