"""Command-line interface for the application."""

from __future__ import annotations

import argparse


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface."""
    parser = _build_parser()
    parser.parse_args(argv)
    print("Hello from the Python CLI Boilerplate.")
    return 0


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run the Python CLI Boilerplate.",
    )
    return parser
