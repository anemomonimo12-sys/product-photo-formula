import os

ENTRY = """Formula: Studio e-commerce photo of [PRODUCT: color+material+finish], centered, filling 80% of frame, on [BACKGROUND: seamless pure-white/pastel #___], [ANGLE: front 3/4 eye-level/45° top-down], [LENS: 85mm, f/8, sharp front-to-back], [LIGHT: softbox upper-left, reflector right, soft shadow beneath], [PROP/SCALE: none/one ___ beside], [STYLE: minimal premium marketplace, true color, legible label]. No hands, added text, watermark, distortion, glare, clutter; square crop. Swap product only; reuse rest catalog-wide.
Example: Matte sage ceramic mug, centered, filling 80%, seamless warm-white background, front 3/4 eye-level, 85mm f/8, softbox upper-left, reflector right, soft shadow, no props, minimal premium, true color; no hands, text, glare, clutter, square crop."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
