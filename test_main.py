"""Graphite Lark checks: the shipped line, the gate, and a clean subprocess run."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

from main import ENTRY_TEXT


def shipped_line() -> str:
    return "I said sorry at 2:59, then at 3:00 I told a stranger you were already handled."


def check_exact() -> None:
    assert ENTRY_TEXT == shipped_line()


def check_gate() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 200
    assert ENTRY_TEXT.strip()
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT
    assert ENTRY_TEXT.count(".") == 1 and ENTRY_TEXT.endswith("handled.")
    assert ENTRY_TEXT.startswith("I said sorry at 2:59")


def check_never_forbidden_patterns() -> None:
    banned = ("envelope", "forehead", "mother, died, sorry", "nod it through", "vacation")
    for word in banned:
        assert word not in ENTRY_TEXT.lower(), word


def check_subprocess_writes_same_bytes() -> None:
    done = subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        capture_output=True,
        text=True,
    )
    assert done.returncode == 0, done.stderr
    raw = (Path("/output") / "entry.txt").read_bytes()
    assert raw.decode("utf-8") == shipped_line()
    assert len(raw) == 78


if __name__ == "__main__":
    check_exact()
    check_gate()
    check_never_forbidden_patterns()
    check_subprocess_writes_same_bytes()
    print("graphite-lark checks passed")
