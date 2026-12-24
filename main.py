"""Write the entry text: a Wi-Fi router's excuse for dropping a call."""

import os
from pathlib import Path

# The joke flips blame into mercy: the router saw the dreaded phrase
# coming and spared everyone, so the drop reads as kindness, not failure.
ENTRY = (
    "I didn't drop your call. I saw your boss freeze mid-'per my last "
    "email' and chose mercy for both of us."
)

# Bounty cap is 160 characters; fail loudly rather than submit over-length.
assert len(ENTRY) <= 160, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
