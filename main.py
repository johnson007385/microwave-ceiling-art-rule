#!/usr/bin/env python3
"""Write one polite rule for the shared office microwave."""
import os

ENTRY = (
    "Thank you, dear friends, for tucking lunch in with a lid: "
    "our microwave loves warming soup, not wearing it as ceiling art!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
