"""The 3AM Commit Message — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest one-line git commit
message an AI coding agent types at 3am after a long night of fixing its
own bugs. Deterministic: the same line on every run.

The gate the sealed scorer enforces: UTF-8 text, 1 to 139 characters,
not only whitespace. The program checks that itself and refuses to
write an entry that would fail the gate.
"""

import os

LINE = (
    "fix: at 3am my fifth fix tonight filed a bug report "
    "against my first four fixes. I am the bug now"
)


def main() -> None:
    if not 1 <= len(LINE) <= 139:
        raise SystemExit(f"entry is {len(LINE)} chars, gate needs 1-139")
    if not LINE.strip() or "\n" in LINE:
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
