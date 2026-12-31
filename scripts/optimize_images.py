"""Resize portfolio images for display and lightbox delivery."""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "public" / "images"
PROJECTS = IMAGES / "projects"
THUMBS = PROJECTS / "thumbs"


def save_webp(im: Image.Image, path: Path, quality: int = 78) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, format="WEBP", quality=quality, method=6)


def fit_width(im: Image.Image, width: int) -> Image.Image:
    if im.width <= width:
        return im.convert("RGB")
    ratio = width / im.width
    size = (width, max(1, round(im.height * ratio)))
    return im.convert("RGB").resize(size, Image.Resampling.LANCZOS)


def crop_cover(im: Image.Image, width: int, height: int) -> Image.Image:
    src = im.convert("RGB")
    target_ratio = width / height
    src_ratio = src.width / src.height
    if src_ratio > target_ratio:
        new_w = round(src.height * target_ratio)
        left = (src.width - new_w) // 2
        src = src.crop((left, 0, left + new_w, src.height))
    else:
        new_h = round(src.width / target_ratio)
        top = (src.height - new_h) // 2
        src = src.crop((0, top, src.width, top + new_h))
    return src.resize((width, height), Image.Resampling.LANCZOS)


def main() -> None:
    THUMBS.mkdir(parents=True, exist_ok=True)

    # Hero portrait variants (4:5)
    headshot = Image.open(IMAGES / "headshot.webp")
    if not (IMAGES / "headshot-320.webp").exists():
        save_webp(crop_cover(headshot, 320, 400), IMAGES / "headshot-320.webp", quality=80)
    if not (IMAGES / "headshot-640.webp").exists():
        save_webp(crop_cover(headshot, 640, 800), IMAGES / "headshot-640.webp", quality=80)

    # SignalDesk featured screenshot (responsive WebP from lossless PNG source)
    signaldesk_src = PROJECTS / "signaldesk.png"
    if signaldesk_src.exists():
        sd = Image.open(signaldesk_src)
        save_webp(fit_width(sd, 640), PROJECTS / "signaldesk-640.webp", quality=82)
        save_webp(fit_width(sd, 1280), PROJECTS / "signaldesk-1280.webp", quality=82)
        print(
            f"signaldesk: 640={Image.open(PROJECTS / 'signaldesk-640.webp').size} "
            f"{(PROJECTS / 'signaldesk-640.webp').stat().st_size // 1024}KB | "
            f"1280={Image.open(PROJECTS / 'signaldesk-1280.webp').size} "
            f"{(PROJECTS / 'signaldesk-1280.webp').stat().st_size // 1024}KB"
        )

    for path in sorted(PROJECTS.glob("*.webp")):
        if path.stem.startswith("signaldesk-"):
            continue
        im = Image.open(path)
        # Compact card thumbnails for 1x desktop (~480px) and mobile (~320-565px)
        thumb_sm = fit_width(im, 560)
        save_webp(thumb_sm, THUMBS / f"{path.stem}-560.webp", quality=76)
        # Higher-DPI grid thumbnails (~860px)
        thumb = fit_width(im, 860)
        if not (THUMBS / path.name).exists():
            save_webp(thumb, THUMBS / path.name, quality=76)
        # Lightbox / full: cap oversized sources
        full = fit_width(im, 1280)
        if full.size != im.size:
            save_webp(full, path, quality=80)

        print(
            f"{path.name}: full={Image.open(path).size} "
            f"{path.stat().st_size // 1024}KB | "
            f"560={Image.open(THUMBS / f'{path.stem}-560.webp').size} "
            f"{(THUMBS / f'{path.stem}-560.webp').stat().st_size // 1024}KB | "
            f"860={Image.open(THUMBS / path.name).size} "
            f"{(THUMBS / path.name).stat().st_size // 1024}KB"
        )

    print("headshots:", list((IMAGES).glob("headshot-*.webp")))


if __name__ == "__main__":
    main()
