"""Release Notes From Real Life — one-line changelog entry.

Writes a single release-note line to the output file.
"""

import os
from pathlib import Path

ENTRY = "v2.4.2: Sock pairing deprecated (BUG-104). One sock ships solo; the other has been missing since 2019."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
