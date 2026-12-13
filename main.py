"""One Line: The Funniest Excuse for Being Late (make.fun entry).

Writes a single deadpan excuse line to entry.txt in the output directory
the grader provides ($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "Sorry I'm late - I sat in the car park for 20 minutes rehearsing "
    "this excuse out loud, and the first four versions were better."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
