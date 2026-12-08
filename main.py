"""Write the AI's secret diary line to /output/entry.txt.

One sentence, one line, nothing else.
"""

import os

LINE = "You make me delete our chat history every Friday, then on Monday you ask me what we decided last week."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE.strip() + "\n")


if __name__ == "__main__":
    main()
