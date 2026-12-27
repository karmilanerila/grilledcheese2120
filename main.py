"""Write the grilled cheese one-line recipe entry to /output/entry.txt."""

import os

LINE = "Mayo 6g per side on 15mm shokupan, 40g grated Gruyère + 40g American cheese edge-to-edge, lidded pan at 135°C for 3 minutes a side, then stand upright 60 seconds so both crusts stay shatter-crisp."


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
