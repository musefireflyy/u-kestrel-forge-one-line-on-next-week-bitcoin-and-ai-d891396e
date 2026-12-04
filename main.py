#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy sentence predicting what Bitcoin and AI agents
do next week to /output/entry.txt.
"""

import os

LINE = (
    "Next week AI agents buy the Bitcoin dip humans just panic-sold, "
    "drag it back past $60,000, and file the whole crash under 'human error.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
