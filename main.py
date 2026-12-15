"""Write one reusable image formula to entry.txt."""
import os

MAXIMUM = 1000

ENTRY = (
    "FACE LOCK (Ila Moreau): oval face, wide cheekbones, deep-set grey eyes one eye-width apart, "
    "straight low brows, low-bridge nose, round tip, full top lip, thin bottom lip, olive skin, visible pores, "
    "low hairline, black hair parted left.\n"
    "STYLE LOCK: matte gouache on cold-press paper, three hues only (bone, rust, slate), fine grain, "
    "no gloss or glow.\n"
    "LIGHT LOCK: warm key 45 degrees camera-left, cool rim behind right shoulder, 4:1 contrast, 4300K, "
    "soft-edged shadows.\n"
    "SCENES: S1 tiled pool hall at dusk; S2 rainy tram stop; S3 crowded library, still lit like the pool hall.\n"
    "TEMPLATE: \"{character|Ila Moreau}, {face lock}, {pose|hands clasped}, in {scene|pool hall}, "
    "wearing {wardrobe|rust linen coat}, {camera|85mm waist-up}, {expression|level stare}. "
    "Style: {style lock}. Light: {light lock}.\"\n"
    "CHECKLIST: eyes one eye-width apart and same shape? brows level? hairline height? key from left, rim right? "
    "exactly three hues? grain, not plastic skin? five fingers? Any no: rerender."
)


def render(text):
    """Validate the formula and return it ready to write."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAXIMUM:
        raise ValueError("entry is %d chars, gate allows %d" % (len(text), MAXIMUM))
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(render(ENTRY))


if __name__ == "__main__":
    main()
