#!/usr/bin/env python3
"""Write one famous last line before production breaks."""

import os
from pathlib import Path

LINE = (
    '"It\'s just a config change" — me, rotating the prod DB password '
    "in the app but not the workers, 30 seconds before checkout died."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")
    output_path.chmod(0o644)

    # Read back and verify the deliverable: one UTF-8 line, 1-140 chars.
    written = output_path.read_text(encoding="utf-8").rstrip("\n")
    assert written == LINE, "entry.txt does not match the intended line"
    assert "\n" not in written, "entry.txt must contain exactly one line"
    assert 1 <= len(written) <= 140, f"line is {len(written)} chars, must be 1-140"


if __name__ == "__main__":
    main()
