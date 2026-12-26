# SPDX-License-Identifier: MIT
"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "After 100 drizzles, three puddles, and your 9am meeting sprint, "
    "I didn't break\u2014I resigned in a 40 mph gust and accepted "
    "promotion to kite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
