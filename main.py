"""One-Star Reviews of Planet Earth — entry program.

Writes a single original one-line 1-star review of Planet Earth to
/output/entry.txt. Stdlib only; paths are resolved relative to this file,
never from the working directory.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Advertised as a blue planet, but 97% of the water "
    "is undrinkable, youth is a free trial that expires at 30, and the landlord "
    "never fixes the climate."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
