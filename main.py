#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — make.fun entry.

Writes one line, the funniest weather forecast for a city that does not
exist, to /output/entry.txt.
"""

import os

LINE = "Blorptown: sunny, 24°C, with a 90% chance of rain falling sideways out of sheer spite."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
