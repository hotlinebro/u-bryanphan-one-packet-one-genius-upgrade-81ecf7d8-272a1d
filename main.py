#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — writes one vivid sentence to /output/entry.txt."""
import os

ENTRY = (
    "Bloom the seasoning in smoking-hot oil with smashed garlic until it crackles, "
    "then simmer the noodles in half the water so the broth turns to a glossy, golden lacquer."
)

# Gate mirrors the sealed scorer: 1-180 chars, one sentence, no banned template words.
BANNED = ("PXIO", "quoter", "swap", "claim", "$0")


def self_check(text):
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert text.strip(), "entry is blank"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    lowered = text.lower()
    for word in BANNED:
        assert word.lower() not in lowered, f"banned word in entry: {word}"
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(self_check(ENTRY))


if __name__ == "__main__":
    main()
