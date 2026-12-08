"""One line of advice for someone starting over.

Writes the line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
The line is a single sentence, 1-120 characters, meant to be acted on today.
"""

import os

LINE = "Today, finish one small thing you've been putting off \u2014 a done task is the first proof your fresh start is real."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
