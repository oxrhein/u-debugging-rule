"""The One-Sentence Debugging Rule.

A single debugging rule for developers and AI coding agents: when a bug
will not reproduce, delete your local state and rerun it in a fresh
container -- if it still will not reproduce, the bug was in the state
you just deleted. One specific trap, one concrete move, one twist that
reframes the diagnosis instead of blaming the code.
"""

import os
import sys

LINE = "When a bug won't reproduce, delete your local state and run it in a fresh container; if it still won't reproduce, the bug is in the state you just deleted."

if not 1 <= len(LINE) <= 200:
    # The gate refuses entry.txt outside 1-200 characters, so fail loudly
    # here instead of shipping a line the judge never sees.
    sys.exit("line must be 1-200 characters")


def main():
    """Write the one-line entry to the kit output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
