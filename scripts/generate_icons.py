"""Generate JH brand icons for favicon, Apple touch, and PWA."""

from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
ICONS = PUBLIC / "icons"

BG = "#075951"
FG = "#FAF9F5"


def draw_mark(size: int) -> Image.Image:
    scale = 32
    im = Image.new("RGBA", (64 * scale, 64 * scale))
    draw = ImageDraw.Draw(im)
    radius = 0 if size >= 180 else 13 * scale
    draw.rounded_rectangle((0, 0, 64 * scale - 1, 64 * scale - 1), radius, fill=BG)
    for points in [
        [(12, 19), (25, 19), (25, 40), (22, 45), (15, 45), (10, 40)],
        [(36, 16), (36, 48)], [(53, 16), (53, 48)], [(36, 32), (53, 32)],
    ]:
        draw.line([(x * scale, y * scale) for x, y in points], fill=FG, width=6 * scale, joint="curve")
    return im.resize((size, size), Image.Resampling.LANCZOS)


def write_svg() -> None:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="13" fill="{BG}"/>
  <path d="M12 19H25V40L22 45H15L10 40M36 16V48M53 16V48M36 32H53" fill="none" stroke="{FG}" stroke-width="6" stroke-linejoin="round"/>
</svg>
"""
    (PUBLIC / "favicon.svg").write_text(svg, encoding="utf-8")


def main() -> None:
    ICONS.mkdir(parents=True, exist_ok=True)

    write_svg()

    sizes = {
        16: ICONS / "favicon-16x16.png",
        32: ICONS / "favicon-32x32.png",
        48: ICONS / "favicon-48x48.png",
        180: PUBLIC / "apple-touch-icon.png",
        192: ICONS / "icon-192.png",
        512: ICONS / "icon-512.png",
    }

    rendered = {size: draw_mark(size) for size in sizes}
    for size, path in sizes.items():
        rendered[size].save(path, format="PNG", optimize=True)

    # Multi-resolution ICO for browsers that ignore SVG
    ico = draw_mark(48)
    ico.save(
        PUBLIC / "favicon.ico",
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48)],
    )

    # Cleanup temp check file if present
    check = PUBLIC / "favicon-check.png"
    if check.exists():
        check.unlink()

    print("Generated icons:")
    for path in [
        PUBLIC / "favicon.svg",
        PUBLIC / "favicon.ico",
        PUBLIC / "apple-touch-icon.png",
        *sizes.values(),
    ]:
        print(f"  {path.relative_to(ROOT)} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
