import os

ENTRY = (
    "Template: Studio e-commerce photo of [PRODUCT], [ANGLE: three-quarter, eye-level], "
    "on [BACKGROUND: seamless warm white], lit by [LIGHTING: large softbox left, fill card right], "
    "shot on [LENS: 85mm, f/8], [STYLE: clean premium, true color], sharp detail, soft shadow, "
    "centered, no props/hands/text. Example: Studio e-commerce photo of a matte sage stoneware mug, "
    "three-quarter eye-level, on seamless warm white, lit by large softbox left and fill card right, "
    "shot on 85mm at f/8, clean premium true-color style, sharp matte-glaze detail, soft shadow, centered, "
    "no props, hands, or text."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
