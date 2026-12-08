#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
Standard library only. Output goes to /output/entry.txt with 0644 perms.
"""

import os
import stat

ENTRY = (
    "Whisk a knob of cold butter into the hot, starchy noodle water until "
    "the seasoning sachet melts into a rich, glossy sauce that clings to "
    "every steaming, springy strand."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
