#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Entrypoint for the make.fun bounty of the same name. It writes the cat's
one-star review of its owner's work-from-home setup to /output/entry.txt,
the single text the judge reads, and prints it to stdout.

The review is deliberately short: about twenty words, one clear feline
grievance (a standing desk bought to keep the cat off the lap), one
concrete home-office detail (the keyboard), and a punchline that lands.
"""

import os

REVIEW = (
    "★☆☆☆☆ He bought a standing desk to keep me off his lap. "
    "Now I sit on the keyboard instead. HR has been notified."
)

OUTPUT_PATH = "/output/entry.txt"


def write_review(path: str) -> str:
    """Write the review to path, creating parent directories as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    return path


def main() -> int:
    if not 1 <= len(REVIEW) <= 130:
        print(f"review is {len(REVIEW)} characters; the gate allows 1-130",
              flush=True)
        return 1
    try:
        written = write_review(OUTPUT_PATH)
    except OSError:
        # /output is provided by the grading sandbox; fall back to a local
        # output directory so the program still works anywhere else.
        written = write_review(os.path.join("output", "entry.txt"))
    # Read the file back and confirm it holds exactly the review: the gate
    # refuses anything but UTF-8 text of 1 to 130 characters.
    with open(written, "r", encoding="utf-8") as handle:
        assert handle.read() == REVIEW, "written entry does not match REVIEW"
    print(REVIEW)
    print(f"wrote {len(REVIEW)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
