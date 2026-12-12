"""Restart Required to Update: The Honest One-Line Popup.

Writes one line to /output/entry.txt: a brutally honest
'Restart Required to Install Updates' popup, at most 199
characters. With MAKEFUN_OUTPUT_DIR unset or empty, it writes
to /output/entry.txt.
"""

import os

LINE = (
    "Restart required to install updates nobody asked for: we "
    "waited three days, then struck mid-screen-share on deadline "
    "day. [Remind me later] is decorative — 47 tabs and one "
    "unsaved paragraph, gone."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the intended line"
    assert "\n" not in written, "entry.txt must be a single line"
    assert 1 <= len(written) <= 199, len(written)
    assert written.strip(), "entry.txt is blank"
    # Guard the closing beat: an edit must not blunt the ending.
    assert written.endswith("unsaved paragraph, gone."), "closing beat changed"


if __name__ == "__main__":
    main()
