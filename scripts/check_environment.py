"""Check the Session 1 starter environment using only the standard library.

This script intentionally does not calculate Game of Life generations.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
PATTERNS = ("block", "blinker", "beacon", "glider")


def validate_pattern(path):
    rows = path.read_text(encoding="utf-8").splitlines()
    if not rows:
        raise ValueError("pattern is empty")
    if not rows[0]:
        raise ValueError("pattern contains an empty first row")
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("pattern rows have inconsistent widths")
    if any(character not in "O." for row in rows for character in row):
        raise ValueError("pattern includes characters other than 'O' and '.'")
    return len(rows), width


def main():
    print("CITF 2002 - Session 1: environment check")
    print("-" * 43)
    print(f"Python version: {sys.version.split()[0]}")
    print(f"Python executable: {sys.executable}")
    print(f"Repository folder: {ROOT}")
    print()

    missing = [name for name in ("src/game_of_life.py", "src/main.py")
               if not (ROOT / name).is_file()]
    if missing:
        print(f"ERROR: Missing starter file(s): {', '.join(missing)}")
        return 1

    for name in PATTERNS:
        path = ROOT / "patterns" / f"{name}.txt"
        try:
            height, width = validate_pattern(path)
        except (OSError, ValueError) as error:
            print(f"ERROR: {name}: {error}")
            return 1
        print(f"OK: {name:8} {height} rows x {width} columns")

    print()
    print("Starter environment is ready.")
    print("Next: run 'python src/main.py' and read the Student Workbook.")
    print("No additional Python packages are required for Session 1.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
