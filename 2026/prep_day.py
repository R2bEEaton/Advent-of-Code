"""Prep the next Advent of Code day: template files, empty test data, open VSCode.

Usage: python prep_day.py [day]   (default: tomorrow's date, Eastern time)
Safe to re-run: never overwrites an existing solution file.
"""
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

YEAR = 2026
LAST_DAY = 12
ROOT = Path(__file__).parent
CODE = ROOT / "code"
TEMPLATE = """from helpers.datagetter import aocd_data_in

din, aocd_submit = aocd_data_in(split=True, numbers=False)



aocd_submit()
"""


def main():
    if len(sys.argv) > 1:
        day = int(sys.argv[1])
    else:
        tomorrow = datetime.now(ZoneInfo("America/New_York")) + timedelta(days=1)
        if tomorrow.year != YEAR or tomorrow.month != 12 or tomorrow.day > LAST_DAY:
            print(f"SKIP: {tomorrow:%Y-%m-%d} is not an AoC {YEAR} puzzle day")
            return
        day = tomorrow.day

    files = []
    for part in "ab":
        f = CODE / f"{day:02d}{part}.py"
        if f.exists():
            print(f"exists, left alone: {f.name}")
        else:
            f.write_text(TEMPLATE)
            print(f"created: {f.name}")
        files.append(str(f))

    (CODE / "testdata1.txt").write_text("")
    print("cleared: testdata1.txt")

    sess = (CODE / "helpers" / "sess").read_text().strip()
    r = requests.get(
        f"https://adventofcode.com/{YEAR}/day/1/input",
        cookies={"session": sess},
        headers={"User-Agent": "github.com/R2bEEaton/Advent-of-Code"},
        timeout=20,
    )
    print("TOKEN OK" if r.status_code == 200 else f"TOKEN BAD: HTTP {r.status_code}")

    subprocess.run(["code", str(ROOT), *files], shell=True)
    print(f"opened VSCode on day {day}")


if __name__ == "__main__":
    main()
