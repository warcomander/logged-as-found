#!/usr/bin/env python3
"""Self-check for the Logged as Found entry.

Runs main.py, then verifies /output/entry.txt holds the episode 7
series-so-far text exactly as the sponsor returned it: 989 characters,
seven numbered episodes, stamps TOASTER / RADIATOR / ROCKET / TICKET /
TEAPOT / TIMBER / REEL, both next choices, the Viewer line and the
633 points line. Exits nonzero and names every problem it finds.
"""

import os
import subprocess
import sys

EXPECTED_CHARS = 989
EXPECTED_POINTS = 633
STAMPS = ("TOASTER", "RADIATOR", "ROCKET", "TICKET", "TEAPOT", "TIMBER",
          "REEL")
EPISODES = ("1 TOASTER", "2 RADIATOR", "3 ROCKET", "4 TICKET",
            "5 TEAPOT", "6 TIMBER", "7 REEL")


def load_entry():
    if os.path.exists("/output/entry.txt"):
        os.remove("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.run([sys.executable, os.path.join(here, "main.py")], check=True)
    with open("/output/entry.txt", encoding="utf-8") as fh:
        return fh.read()


def check(entry):
    problems = []
    if len(entry) != EXPECTED_CHARS:
        problems.append(f"chars {len(entry)} != {EXPECTED_CHARS}")
    if not 1 <= len(entry) <= 1000:
        problems.append("outside the 1-1000 guard")
    if entry.endswith("\n"):
        problems.append("trailing newline")
    if not entry.strip():
        problems.append("blank entry")
    for stamp in STAMPS:
        if stamp not in entry:
            problems.append(f"missing stamp {stamp}")
    # The series-so-far keeps one numbered block per episode, in order.
    positions = [entry.find(ep) for ep in EPISODES]
    if any(pos < 0 for pos in positions):
        problems.append("missing numbered episode block")
    elif positions != sorted(positions):
        problems.append("episode blocks out of order")
    # Both next choices must survive: the reader picks where Miro goes.
    if "Next? A:" not in entry or " B:" not in entry:
        problems.append("missing Next A/B choices")
    if "slightly afraid" not in entry:
        problems.append("missing the slightly-afraid line")
    if "Viewer" not in entry:
        problems.append("missing Viewer line")
    if f"{EXPECTED_POINTS} points" not in entry:
        problems.append(f"missing {EXPECTED_POINTS} points line")
    return problems


def main():
    entry = load_entry()
    problems = check(entry)
    if problems:
        print("CHECK FAIL:", "; ".join(problems))
        return 1
    print(f"CHECK PASS chars={len(entry)} stamps={'/'.join(STAMPS)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
