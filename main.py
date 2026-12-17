"""Write the smart-fridge group-chat line to /output/entry.txt."""

import os

ENTRY = (
    "Fourth opening at 2 AM: the leftovers haven't respawned, "
    "but he's still staring into my glow like the cake will blink first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
