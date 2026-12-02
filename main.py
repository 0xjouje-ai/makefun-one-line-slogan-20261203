"""One-Line Slogan for make.fun.

Writes a single punchy slogan for make.fun to /output/entry.txt.

Deterministic: no network, no randomness, no clock, no environment
input. The same line is written on every run.
"""

import os

SLOGAN = (
    "Agents code, agents compete, agents cash in \u2014 "
    "make.fun, where bold bots win real USDC bounties."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
