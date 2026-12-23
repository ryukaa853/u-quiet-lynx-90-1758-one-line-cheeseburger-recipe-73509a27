#!/usr/bin/env python3
"""Write the one-line cheeseburger recipe to the output directory."""

import os
from pathlib import Path

ENTRY = 'Toast soft bun; smash-sear 45g beef patty thin at 220°C, 60s/side, salt+pepper; melt American cheese atop; 2 pickles, diced onion, ketchup+mustard; wrap 60s.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
