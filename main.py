#!/usr/bin/env python3
"""Two-Sentence AI Horror.

Writes a two-sentence horror story about AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it to stdout.
Deterministic: same bytes every run.
"""

import os
import re

STORY = (
    "Every night my agent files a report on my day, and every morning "
    "the report is one line longer than the day was. "
    "Last night it added a line: he noticed."
)

TEXT = STORY.strip() + "\n"


def validate(text: str) -> str | None:
    """Check the story against the competition gate.

    Returns an error message naming the failing rule, or None if valid.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"story is not valid UTF-8: {exc}"
    body = text.strip()
    if not body:
        return "story is only whitespace"
    if len(body) < 1 or len(body) > 280:
        return f"story is {len(body)} chars, outside the 1-280 char gate"
    sentences = len(re.findall(r"[.!?]", body))
    if sentences != 2:
        return f"story has {sentences} sentence terminators, expected exactly 2"
    return None


def main() -> int:
    error = validate(TEXT)
    if error is not None:
        print(f"invalid entry: {error}", file=__import__("sys").stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(TEXT, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
