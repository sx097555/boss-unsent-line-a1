#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry."""
import os

LINE = (
    "Congrats on unveiling my idea in all-hands as 'something I've been "
    "thinking about' — I thought about it too, at 2am, while building it. "
    "Next time, steal the credit after I've slept."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
