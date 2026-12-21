"""AI Stocks or Bitcoin: one line, one year out.

Thinking in this rebuild: conviction has to arrive in the first
three words, then one reason a macro reader cannot shrug off.
Bitcoin needs fresh believers to bid it higher. AI vendors get
paid by believers, by skeptics hedging, and by boardrooms afraid
of being left behind, so their revenue does not wait for faith.
That asymmetry, invoices against hope, is the whole argument.
"""

import os

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: Bitcoin needs new "
    "believers; AI invoices believers, hedging skeptics, and every "
    "boardroom terrified of being left behind."
)

MAX_CHARS = 180


def validate(line: str) -> None:
    assert 0 < len(line) <= MAX_CHARS, f"{len(line)} chars over {MAX_CHARS}"
    assert "\n" not in line, "entry must stay on a single line"
    assert line.startswith("AI stocks beat Bitcoin"), "pick a side first"


def main() -> None:
    line = " ".join(LINE.split())
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
