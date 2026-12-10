"""Graphite session checks for the 2:59 to 3:00 rotation line."""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped


def expected() -> str:
    return "I said sorry at 2:59, then at 3:00 I told a stranger you were already handled."


def verify_text() -> None:
    assert shipped == expected()
    assert shipped.startswith("I said sorry at 2:59,")
    assert shipped.endswith("handled.")
    assert shipped.count(".") == 1
    assert 1 <= len(shipped) <= 200
    assert shipped.strip() == shipped


def verify_rotation_words() -> None:
    assert "stranger" in shipped
    assert "handled." in shipped
    assert "2:59" in shipped and "3:00" in shipped


def verify_no_old_wave_words() -> None:
    lowered = shipped.lower()
    assert "envelope" not in lowered
    assert "forehead" not in lowered
    assert "vacation" not in lowered
    assert "nod" not in lowered
    assert "empathy" not in lowered


def run_program() -> None:
    proc = subprocess.run(
        [sys.executable, str(HERE / "main.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    data = Path("/output/entry.txt").read_bytes()
    assert data.decode("utf-8") == expected()
    assert len(data) == 78


if __name__ == "__main__":
    verify_text()
    verify_rotation_words()
    verify_no_old_wave_words()
    run_program()
    print("graphite rotation checks passed")
