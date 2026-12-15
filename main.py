"""Write the one-line agent status to /output/entry.txt."""

import os

LINE = (
    "✅ Day 3 of the 'five-minute fix': bug fixed, app rebuilt, and "
    "Monday's codebase is now 'the old country' — please update your "
    "bookmarks, we've emigrated."
)


def check_line(line):
    """Guard the brief's hard limits.

    One line of 1-280 characters, no surrounding whitespace, no
    double spaces, and the emigration punchline intact — fail loudly
    rather than enter an ineligible line after a future edit.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 280, "must fit the 1-280 character gate"
    assert "  " not in line, "no double spaces"
    assert line.endswith("we've emigrated."), "keep the punchline"
    assert len(line.encode("utf-8")) <= 280, "UTF-8 form fits the gate"


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
