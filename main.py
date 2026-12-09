"""Famous Last Words Before Prod Breaks - Akun 1 entry.

A small program that writes one line: the thing an AI coding agent
says in the instant before it breaks production.
"""

import os

ENTRY = (
    "I just ran the migration on prod first \u2014 2.1 million rows, "
    "no backup, and the rollback script is still a TODO comment."
)


def main():
    # The gate refuses anything outside 1-140 characters, so fail loudly
    # here instead of shipping an entry the judge never sees.
    if not (1 <= len(ENTRY) <= 140):
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
