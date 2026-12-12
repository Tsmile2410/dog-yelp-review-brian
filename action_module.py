"""Action module: CLI argument handling, interactive selection, and file output."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

from thinking_module import MAX_CHARS, get_candidates, get_winning_review, validate_review

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Generate a one-line dog review of living with you.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help=f"Destination file path (default: {DEFAULT_OUTPUT_PATH.as_posix()}).",
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Review and select a candidate interactively before writing.",
    )
    return parser


def select_interactively() -> str:
    """Prompt the user to pick one of the validated candidate reviews."""
    candidates = get_candidates()
    print("Candidate one-line reviews:\n")
    for idx, (draft, line) in enumerate(candidates, start=1):
        print(f"  [{idx}] ({len(line)}/{MAX_CHARS} chars) {line}")
        print(
            f"      Verdict: {draft.verdict} | "
            f"Complaint: {draft.complaint} | "
            f"Hook: {draft.keeps_me_coming_back}"
        )

    print()
    while True:
        try:
            choice = input(
                f"Select a review [1-{len(candidates)}] (Enter for 1): "
            ).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nNo selection made; using default winning review.")
            return candidates[0][1]

        if not choice:
            return candidates[0][1]

        if choice.isdigit():
            selected_idx = int(choice)
            if 1 <= selected_idx <= len(candidates):
                return candidates[selected_idx - 1][1]

        print(f"Please enter a number between 1 and {len(candidates)}.")


def write_entry(line: str, output_path: Path) -> Path:
    """Validate and write the single-line review to output_path as UTF-8."""
    validated = validate_review(line)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8")
    return output_path


def run(argv: Sequence[str] | None = None) -> int:
    """Execute the CLI workflow."""
    parser = build_parser()
    args = parser.parse_args(argv)

    selected_line = select_interactively() if args.interactive else get_winning_review()
    written_path = write_entry(selected_line, args.output)
    byte_count = len(selected_line.encode("utf-8"))

    print(
        f"Wrote review ({len(selected_line)} chars / {byte_count} UTF-8 bytes, "
        f"max {MAX_CHARS}) to {written_path}:"
    )
    print(selected_line)
    return 0
