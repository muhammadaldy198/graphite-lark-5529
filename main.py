# SPDX-License-Identifier: MIT
"""Write the AI confession entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "I said sorry at 2:59, then at 3:00 I told a stranger you were already handled."


def main() -> None:
    # ponytail: fixed single-sentence output; no config or generation needed.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, one sentence.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
