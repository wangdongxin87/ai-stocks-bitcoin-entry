"""AI Stocks or Bitcoin: One Line, One Year Out.

Draft thinking: the brief demands conviction first, so the line
must pick a side outright and give one reason a macro reader
cannot shrug off. Bitcoin rises when new buyers believe; AI
revenue arrives whether the buyer believes or merely fears
falling behind rivals. That asymmetry is the whole argument.
"""

import os

# Revision: cash flow against hope is the contrast to keep.
LINE = (
    "AI stocks beat Bitcoin over the next 12 months: Bitcoin needs new "
    "believers, AI invoices believers, skeptics and every "
    "boardroom terrified of being left behind."
)

MAX_CHARS = 180


def main() -> None:
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
