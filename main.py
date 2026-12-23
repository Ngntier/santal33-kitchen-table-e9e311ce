import os

TEXT = """Santal-inspired kitchen perfume (not original), 100g, ~20%.
Need 0.1g scale, glass bottle. Weigh in order:
Perfumer's alcohol 80.0g
Sandalwood oil 6.0g
Cedarwood oil 3.0g
Cardamom oil 1.2g
Iris butter, 10% in alcohol 3.0g
Violet leaf, 10% in alcohol 1.0g
Ambroxan, 10% in alcohol 2.5g
Leather accord, 10% in alcohol 0.8g
Papyrus oil 1.0g
Iso E Super 1.5g
Total: 100.0g.
1) Alcohol first, then iris; swirl till dissolved.
2) Add sandalwood, cedar, papyrus, Iso E; swirl.
3) Cardamom, violet, leather last; cap tight.
4) Shake 30s daily x7, then dark/cool rest 3 weeks (4-week maceration). Decant to sprayer.
Smell: spiced-green top, powdery iris heart, creamy sandalwood-cedar-leather drydown, ambrox warmth. Too sharp? Next: -0.3g cardamom, +0.3g sandalwood. Too powdery? -1.0g iris, +1.0g alcohol.
Label date/ingredients; store dark, cool.
SAFETY: Patch-test inner elbow 24h; stop if red/itchy. Avoid eyes/broken skin; keep from kids/flames. Personal use; check IFRA limits.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
