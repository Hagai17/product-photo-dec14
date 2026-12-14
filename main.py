import os

ENTRY = 'SWAP ONLY [PRODUCT]; all other slots locked, paste as-is:\n"Photorealistic studio photo of [PRODUCT: color + material + shape], centered, filling 70% of a vertical 4:5 frame, nothing cropped. [BACKGROUND: seamless warm off-white #F7F3EC, soft contact shadow]. [LIGHTING: large softbox upper-left at 45°, white fill card right, gentle rim light]. [ANGLE: straight-on, 15° above]. [LENS: 85mm, f/8, tack-sharp front-to-back, true colors]. [STYLE: minimalist premium e-commerce hero shot]. No hands, props, text, watermark, harsh reflections, or distortion."\nEXAMPLE: "Amber glass serum dropper bottle, blank cream label, centered on seamless warm off-white, softbox upper-left, straight-on 15° above, 85mm f/8, minimalist hero shot, one droplet on the tip, label tack-sharp."'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
