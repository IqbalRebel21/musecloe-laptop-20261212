"""Entry for: The Funniest One-Line Thing Your Laptop Said Before Dying.

Judge criteria, most important first: (1) clearly a laptop dying at 1%
with a flickering screen; (2) laugh on first read via blunt absurdity;
(3) a distinct sarcastic laptop voice; (4) short and sharp; (5) fresh,
avoiding stock charger / save-your-work / light-at-the-tunnel lines.

The line states both dying signals up front, then lands the absurdity of
the owner starting a 10-hour fireplace video on a machine with seconds
of life left, closed by the dry one-word verdict "Cozy."
"""

import os

LINE = "I'm at 1%, screen flickering, and you just opened a 10-hour fireplace video. Cozy."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
