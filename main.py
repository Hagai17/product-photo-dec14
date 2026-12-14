"""Swap-only studio product-photo prompt formula.

Only the product description is meant to change between uses.  Every
other photographic decision -- backdrop, lighting, angle, lens and
style -- is locked to a concrete default so that swapping in a new
product yields a consistent e-commerce hero shot instead of a fresh
round of prompt guesswork.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The single slot a user replaces: colour + material + shape keeps the
# description concrete enough for an image model to render faithfully.
PRODUCT_SLOT = "[PRODUCT: color + material + shape]"

# Locked slots, in the order they appear in the formula.  Keeping them
# as named pieces (rather than one opaque string) makes each default
# individually reviewable and lets validate() prove none was dropped
# or duplicated during an edit.
LOCKED_SLOTS = {
    "BACKGROUND": "seamless warm off-white #F7F3EC, soft contact shadow",
    "LIGHTING": "large softbox upper-left at 45°, white fill card right, gentle rim light",
    "ANGLE": "straight-on, 15° above",
    "LENS": "85mm, f/8, tack-sharp front-to-back, true colors",
    "STYLE": "minimalist premium e-commerce hero shot",
}

HEADER = "SWAP ONLY [PRODUCT]; all other slots locked, paste as-is:"

FRAMING = (
    "centered, filling 70% of a vertical 4:5 frame, nothing cropped."
)

NEGATIVES = (
    "No hands, props, text, watermark, harsh reflections, or distortion."
)

# One fully resolved example, so a first-time user sees exactly what a
# finished, shootable prompt looks like before swapping their product in.
EXAMPLE = (
    'EXAMPLE: "Amber glass serum dropper bottle, blank cream label, '
    "centered on seamless warm off-white, softbox upper-left, "
    "straight-on 15° above, 85mm f/8, minimalist hero shot, "
    'one droplet on the tip, label tack-sharp."'
)


def build_formula() -> str:
    """Assemble the quoted prompt from its slots, in reading order."""
    locked = " ".join(
        f"[{name}: {value}]." for name, value in LOCKED_SLOTS.items()
    )
    return (
        f'"Photorealistic studio photo of {PRODUCT_SLOT}, '
        f"{FRAMING} {locked} {NEGATIVES}\""
    )


def build_entry() -> str:
    """Return the complete three-line entry text (no trailing newline)."""
    return "\n".join((HEADER, build_formula(), EXAMPLE))


def validate(entry: str) -> None:
    """Fail loudly if an edit broke the formula's invariants.

    The entry is only useful while exactly one slot is swappable and
    every locked default survives intact, so those properties are
    checked on every run rather than assumed.
    """
    lines = entry.splitlines()
    if len(lines) != 3:
        raise ValueError(f"entry must be 3 lines, got {len(lines)}")
    slot_count = entry.count(PRODUCT_SLOT)
    if slot_count != 1:
        raise ValueError(
            f"exactly one swappable [PRODUCT] slot required, found {slot_count}"
        )
    for name, value in LOCKED_SLOTS.items():
        slot = f"[{name}: {value}]"
        if entry.count(slot) != 1:
            raise ValueError(f"locked slot {name} missing or duplicated")
    if not lines[2].startswith("EXAMPLE: "):
        raise ValueError("third line must be the worked example")
    if NEGATIVES not in entry:
        raise ValueError("negative constraints were dropped")


def main() -> Path:
    entry = build_entry()
    validate(entry)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically via a sibling temp file so a crash mid-write
    # can never leave a truncated entry behind for the judge to read.
    tmp_path = OUTPUT_PATH.with_suffix(".txt.tmp")
    tmp_path.write_text(entry + "\n", encoding="utf-8", newline="\n")
    tmp_path.replace(OUTPUT_PATH)
    return OUTPUT_PATH


if __name__ == "__main__":
    main()
