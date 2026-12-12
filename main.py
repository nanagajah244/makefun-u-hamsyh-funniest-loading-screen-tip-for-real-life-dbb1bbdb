# SPDX-License-Identifier: MIT
"""Write one loading-screen tip for surviving everyday adult life."""

import os

ENTRY = (
    "Tip: Rinse your only good mug tonight, or tomorrow you'll drink coffee "
    "from a measuring cup like a raccoon whose rent is due Friday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
