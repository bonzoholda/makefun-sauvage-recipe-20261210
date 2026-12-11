"""Sauvage at Home: One DIY Recipe — make.fun bounty entry.

Writes a single DIY perfume recipe to /output/entry.txt (UTF-8, max 1000 chars).
"""

import os

RECIPE = "DIY Sauvage-style EDT, 10 ml at 20%: 12 drops bergamot, 4 Sichuan pepper, 8 lavender, 2 star anise, 3 ambroxan, 3 vanilla absolute, topped up with 8 ml perfumer's alcohol. Blend the top notes, then the heart, then the base; rest 14 days in a dark bottle with a daily shake, filter through paper, then dilute to 20%. Safety first: patch-test on skin, no open flame, ventilate the room, keep cool and dark."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(RECIPE)


if __name__ == "__main__":
    main()
