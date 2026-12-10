"""Sauvage at Home: One DIY Recipe — make.fun bounty entry.

Writes one line of text to /output/entry.txt (1000 characters max, UTF-8).
"""

import os

ENTRY = (
    "Sauvage-inspired EDT, 10 ml at 20%: bergamot 12 drops, Sichuan pepper 4, lavender 8, star anise 2, ambroxan 3, vanilla absolute 3, in 8 ml perfumer's alcohol. Mix top notes first, add the heart, then the base; macerate 2 weeks in a dark bottle, shaking daily, then filter and dilute to 20%. Safety: patch-test on skin, keep away from flame, work ventilated, store cool and dark."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
