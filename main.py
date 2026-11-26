"""Write one office-life joke to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic: the same single line on every run, byte for byte.
"""

import os

JOKE = (
    "Unlimited PTO sounded great until I realized nobody takes a day off, "
    "because asking for one feels like quitting."
)


def main() -> None:
    # The gate requires 1-200 characters; keep the entry well inside it.
    assert 1 <= len(JOKE) <= 200, "joke must be one line under 200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
