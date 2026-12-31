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


def fit_box(im: Image.Image, max_width: int, max_height: int) -> Image.Image:
    scale = min(1.0, max_width / im.width, max_height / im.height)
    if scale >= 1.0:
        return im.convert("RGB")
    size = (max(1, round(im.width * scale)), max(1, round(im.height * scale)))
    return im.convert("RGB").resize(size, Image.Resampling.LANCZOS)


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
        save_webp(fit_width(sd, 660), PROJECTS / "signaldesk-660.webp", quality=82)
        save_webp(fit_width(sd, 1280), PROJECTS / "signaldesk-1280.webp", quality=82)
        print(
            f"signaldesk: 660={Image.open(PROJECTS / 'signaldesk-660.webp').size} "
            f"{(PROJECTS / 'signaldesk-660.webp').stat().st_size // 1024}KB | "
            f"1280={Image.open(PROJECTS / 'signaldesk-1280.webp').size} "
            f"{(PROJECTS / 'signaldesk-1280.webp').stat().st_size // 1024}KB"
        )

    for path in sorted(PROJECTS.glob("*.webp")):
        if path.stem.startswith("signaldesk-"):
            continue
        im = Image.open(path)
        # Compact card thumbnails matching .preview inner box (580x316 covers 1x desktop & 1.75x mobile)
        thumb_sm = fit_box(im, 580, 316)
        save_webp(thumb_sm, THUMBS / f"{path.stem}-580.webp", quality=76)
        # Higher-DPI grid thumbnails (~860px)
        thumb = fit_width(im, 860)
        if not (THUMBS / path.name).exists():
            save_webp(thumb, THUMBS / path.name, quality=76)
        # Lightbox / full: cap oversized sources
        full = fit_width(im, 1280)
        if full.size != im.size:
            save_webp(full, path, quality=80)

        sm_path = THUMBS / f"{path.stem}-580.webp"
        print(
            f"{path.name}: full={Image.open(path).size} "
            f"{path.stat().st_size // 1024}KB | "
            f"580={Image.open(sm_path).size} "
            f"{sm_path.stat().st_size // 1024}KB | "
            f"860={Image.open(THUMBS / path.name).size} "
            f"{(THUMBS / path.name).stat().st_size // 1024}KB"
        )

    print("headshots:", list((IMAGES).glob("headshot-*.webp")))


if __name__ == "__main__":
    main()
