"""Restart Required to Update: The Honest One-Line Popup entry for make.fun.

Competition: u-bryanphan-restart-required-to-update-the-honest-one-38780de7
Task: write one brutally honest 'Restart Required to Install Updates'
popup line (at most 199 characters) to /output/entry.txt.
Gate: UTF-8 text, 1 to 199 characters, not only whitespace.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the grading sandbox MAKEFUN_OUTPUT_DIR is unset and /output is used.
Only the Python standard library is used, so it runs in the sandbox
with no network and nothing installed.

The line is original, written for this entry. Its honesty is the joke:
the popup admits the update changes nothing the user will notice, yet
it deliberately chose the worst possible moment -- an unsaved
spreadsheet, 47 open tabs, and a live screen-share -- to demand a
restart. The closing sting, "Snooze is decorative," names the fake
choice every such popup offers: the button exists, but it does nothing.
Concrete details, painful timing, and a quotable punchline in one line.
"""

import os
import sys

LINE = (
    "Restart required: this update fixes nothing you'll notice, but I waited "
    "for your unsaved spreadsheet, 47 tabs, and a live screen-share to "
    "announce it. Snooze is decorative."
)

MAX_CHARS = 199


def main():
    problems = []
    if not 1 <= len(LINE) <= MAX_CHARS:
        problems.append(f"line is {len(LINE)} characters (must be 1-{MAX_CHARS})")
    if not LINE.strip():
        problems.append("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        problems.append("line must be a single line")
    try:
        LINE.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"line is not encodable as UTF-8: {exc}")
    if problems:
        for problem in problems:
            print(f"main.py: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"main.py: wrote {target} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
