"""One-line excuse for oversleeping (make.fun entry, stdlib only).

Writes the fixed entry line deterministically to /output/entry.txt.
"""

import os

ENTRY = "My smartwatch scored my sleep 62, so I stayed in bed for extra credit."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
