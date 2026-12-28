"""Write the perfect grilled cheese one-line recipe to /output/entry.txt."""

import os

LINE = (
    "Spread 10g soft butter edge-to-edge on 70g sourdough, fill 50g aged "
    "cheddar + 30g mozzarella, press with a 500g weight at 135°C for 180s, "
    "flip 150s, rest 45s so the cheese skirt crisps."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
