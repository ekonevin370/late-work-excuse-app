#!/usr/bin/env python3
"""Write one funny late-to-work excuse, framed as an app description."""

import os

ENTRY = (
    "Alibi generates a boss-proof excuse for being late, plus matching "
    "proof, in one tap — today's: a goose held my bus hostage and "
    "demanded bread as ransom."
)


def main() -> None:
    # Guard the brief's limits: one line, at most 160 characters.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
