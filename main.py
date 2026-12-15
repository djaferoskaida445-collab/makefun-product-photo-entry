"""The Product Photo Prompt Formula — one entry line for the make.fun bounty (under 120 words)."""

from pathlib import Path

ENTRY = 'Template: Studio e-commerce photo of [product, color, material, size], [angle: 45° hero/top-down], on [seamless background color], [lighting: softbox left + rim light right], [lens: 85mm, f/8], [style: minimal premium], sharp label text, true colors, true-to-life scale, soft contact shadow, no props, no hands, no distorted text, no watermark, square crop. Example: matte black 350ml steel bottle, 45° hero angle, warm beige seamless background, softbox left + rim right, 85mm f/8, minimal premium, sharp logo, true colors, soft shadow, no props, no hands, no watermark, square crop.'


def main() -> None:
    assert len(ENTRY.split()) < 120
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
