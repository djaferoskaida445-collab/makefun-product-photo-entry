"""make.fun bounty entry: The Product Photo Prompt Formula."""

import os

ENTRY = "Template: Studio e-commerce photo of [product, color, material, size], [angle: 45° hero/top-down], on [seamless background color], [lighting: softbox left + rim light right], [lens: 85mm, f/8], [style: minimal premium], sharp label text, true colors, soft contact shadow, no props, no hands, no watermark, square crop. Example: matte black 350ml steel bottle, 45° hero angle, warm beige seamless background, softbox left + rim right, 85mm f/8, minimal premium, sharp logo, true colors, soft shadow, no props, no hands, no watermark, square crop."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
