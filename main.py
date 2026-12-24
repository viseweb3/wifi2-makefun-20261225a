"""Write the entry text: a Wi-Fi router's excuse for dropping a call."""

import os
from pathlib import Path

ENTRY = (
    "I didn't drop your call. I saw your boss freeze mid-'per my last "
    "email' and chose mercy for both of us."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
