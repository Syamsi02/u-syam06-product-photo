"""Write the entry formula to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA: Studio photo of [product] on [seamless background colour], "
    "[lighting: softbox left + rim light right], camera at [angle: 45-degree hero / straight-on], "
    "[lens: 85mm, f/8], [style: clean minimal], sharp label, true colours, soft shadow, "
    "no props, no hands, no text.\n"
    "EXAMPLE: Studio photo of a matte-black travel mug on warm beige seamless, "
    "softbox left + rim light right, camera at 45-degree hero angle, 85mm f/8, "
    "clean minimal style, sharp logo, true colours, soft shadow, no props, no hands, no text."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
