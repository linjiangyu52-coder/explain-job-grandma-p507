"""Explain Your Job to Grandma in One Line.

The job: AI trainer. The explanation has to do three things at
once -- name the job, translate it into kitchen-table words, and
land a laugh grandma recognises from her own family. So the line
gives the robot the manners, gives strangers the gratitude, and
leaves the trainer's own kids as the punchline.

Writes the single sentence to /output/entry.txt (the folder can
be overridden with the OUTPUT_DIR environment variable).
"""

import os
import re
from pathlib import Path

MAX_WORDS = 25

LINE = (
    "Grandma, I'm an AI trainer: I read a robot's rudest thoughts all day "
    "so strangers thank it for manners my own kids never learned."
)


def check(line: str) -> int:
    """Validate the contest rules and return the word count."""
    words = re.findall(r"[A-Za-z']+", line)
    if not words:
        raise ValueError("the line is empty")
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words is over the {MAX_WORDS}-word cap")
    sentences = [part for part in re.split(r"[.!?]+", line) if part.strip()]
    if len(sentences) != 1 or not line.rstrip().endswith("."):
        raise ValueError("the entry must be exactly one sentence")
    if "grandma" not in line.lower():
        raise ValueError("the line must speak to grandma")
    return len(words)


def write_entry(line: str) -> Path:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    count = check(LINE)
    target = write_entry(LINE)
    print(LINE)
    print(f"({count} words, written to {target})")


if __name__ == "__main__":
    main()
