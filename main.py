"""Writes the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA: \"Studio product photo of [PRODUCT: material, color, finish], "
    "[POSE: standing/45-degree hero/flat-lay], centered on seamless [BACKGROUND: "
    "matte white/pastel/brand color], soft diffused key light upper-left, gentle "
    "fill right, subtle rim light, natural soft shadow beneath, shot on 85mm, "
    "f/8, eye-level, tack-sharp texture, true-to-life color, clean negative space, "
    "no text, no hands, no props.\"\n"
    "EXAMPLE: \"Studio product photo of a matte sage ceramic mug, 45-degree hero "
    "pose, centered on seamless warm-white background, soft diffused key light "
    "upper-left, gentle fill right, subtle rim light, real soft shadow beneath, "
    "shot on 85mm lens, f/8, eye-level, tack-sharp glaze texture, true-to-life "
    "color, clean negative space, no text, no hands, no props.\""
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
