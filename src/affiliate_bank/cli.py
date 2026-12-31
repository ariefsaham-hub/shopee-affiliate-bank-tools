"""Command line interface: audit a product bank Markdown file."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import audit_bank, render_report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="affiliate-bank",
        description="Audit a Markdown affiliate product bank. Links are read, never opened.",
    )
    parser.add_argument("bank", help="Path to the product bank Markdown file")
    parser.add_argument(
        "--block",
        action="append",
        default=[],
        metavar="TERM",
        help="Product name term that must not appear in the bank (repeatable)",
    )
    args = parser.parse_args(argv)

    text = Path(args.bank).read_text(encoding="utf-8")
    report = audit_bank(text, blocked_terms=args.block)
    print(render_report(report))
    return 0 if report.ok else 1


if __name__ == "__main__":
    sys.exit(main())
