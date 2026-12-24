"""One vivid five-minute high-protein snack bowl, in one line.

The bowl leans on a savoury contrast: thick Greek yogurt folded
with tuna, cucumber for crunch, lemon for brightness and chili
flakes for heat. Everything comes straight from the fridge or
the cupboard, so nothing needs cooking and the whole bowl is
ready in about three minutes.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "Stir a drained tuna pouch into 1 cup Greek yogurt with "
    "cucumber, lemon juice, chili flakes and pepper; eat with "
    "crackers—cold, tangy, crunchy, about 45g protein in 3 minutes."
)


def main() -> None:
    # One plain-text recipe line, at most 180 characters.
    assert len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # Stdout mirrors entry.txt exactly for local checking,
    # so a quick terminal run shows the judged line verbatim.
    print(ENTRY)


if __name__ == "__main__":
    main()
