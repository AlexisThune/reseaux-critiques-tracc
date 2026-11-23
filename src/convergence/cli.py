"""Command-line entry point: `uv run convergence <step>`."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="convergence")
    parser.add_argument("step", choices=["data", "qa", "analysis", "figures"])
    args = parser.parse_args()

    if args.step == "data":
        from convergence import download

        for p in download.all_sources():
            print(f"ok  {p}")
    elif args.step == "qa":
        from convergence import qa

        for p in qa.networks_map():
            print(f"ok  {p}")
    else:
        raise SystemExit(f"Step '{args.step}' not implemented yet.")
