"""Your Fridge's Funniest One-Line Complaint About You.

Writes exactly one deterministic line to /output/entry.txt.
The fridge is petty, precise with numbers, and ends with a short verdict.
"""

import os

LINE = (
    "At 2:47 a.m. you opened me for the 14th time, stared at the same "
    "3 eggs as if they'd finally become dinner, then ordered takeout "
    "— I'm not a fridge, I'm a nightlight for your indecision."
)


def output_path():
    """Use the grader's /output when available, else a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
