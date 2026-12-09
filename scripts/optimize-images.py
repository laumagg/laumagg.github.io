"""Shrink oversized images in uploads/ so pages load fast.

Usage (from the repo root; needs ffmpeg and ffprobe on PATH):
    python scripts/optimize-images.py            # show what would change
    python scripts/optimize-images.py --apply    # change the files

Rules:
- Hero images (uploads/headers/) at most 2560 px wide; every other image at
  most 1920 px on its longest side. Smaller images keep their size.
- JPEG: re-encoded at high quality (-q:v 3), same file name.
- PNG with real transparency: resized and kept as PNG.
- PNG without transparency, larger than 400 KB: converted to JPEG (same
  name, .jpg). References in pages/, _data/ and main.markdown are updated.
- A file is only replaced when the new one is smaller. uploads/DB/ is skipped
  (kept on purpose, see CONTENT_TODO.md). Originals stay in git history.
"""
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UPLOADS = ROOT / "uploads"
SKIP = {UPLOADS / "DB"}
HERO_DIR = UPLOADS / "headers"
HERO_MAX_WIDTH = 2560
OTHER_MAX_SIDE = 1920
PNG_TO_JPEG_MIN_BYTES = 400 * 1024
JPEG_QUALITY = "3"  # ffmpeg -q:v, 2 (best) .. 31; 3 is about quality 85-90
REFERENCE_FILES = [*(ROOT / "pages").glob("*.markdown"), *(ROOT / "_data").glob("*.yml"), ROOT / "main.markdown"]


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=codec_name,width,height,pix_fmt", "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout
    return json.loads(out)["streams"][0]


def uses_transparency(path):
    """True if any pixel is not fully opaque (an alpha channel alone isn't enough)."""
    out = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", str(path), "-vf", "alphaextract,signalstats,metadata=print:key=lavfi.signalstats.YMIN",
         "-f", "null", "-"], capture_output=True, text=True).stderr
    values = [int(line.rsplit("=", 1)[1]) for line in out.splitlines() if "YMIN=" in line]
    if not values and "rgba" in probe(path)["pix_fmt"]:
        raise RuntimeError(f"could not read the alpha channel of {path}")
    return bool(values) and min(values) < 255


def scale_filter(path, width, height):
    if path.parent == HERO_DIR:
        return f"scale='min({HERO_MAX_WIDTH},iw)':-2" if width > HERO_MAX_WIDTH else None
    if max(width, height) > OTHER_MAX_SIDE:
        return f"scale='if(gt(iw,ih),{OTHER_MAX_SIDE},-2)':'if(gt(iw,ih),-2,{OTHER_MAX_SIDE})'"
    return None


def encode(src, dst, scale, as_jpeg):
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src)]
    if scale:
        cmd += ["-vf", scale]
    if as_jpeg:
        cmd += ["-q:v", JPEG_QUALITY, "-pix_fmt", "yuvj420p"]
    else:
        cmd += ["-compression_level", "100", "-pred", "mixed"]
    subprocess.run(cmd + [str(dst)], check=True)


def remove(path):
    """Delete a file, retrying briefly: Windows can hold a lock right after ffmpeg exits."""
    for _ in range(20):
        try:
            path.unlink()
            return
        except PermissionError:
            time.sleep(0.25)
    path.unlink()


def update_references(old, new):
    old_url, new_url = "/" + old.relative_to(ROOT).as_posix(), "/" + new.relative_to(ROOT).as_posix()
    for f in REFERENCE_FILES:
        text = f.read_text(encoding="utf-8")
        if old_url in text:
            f.write_text(text.replace(old_url, new_url), encoding="utf-8")
            print(f"    reference updated in {f.relative_to(ROOT)}")


def main(apply):
    saved = 0
    for path in sorted(UPLOADS.rglob("*")):
        if not path.is_file() or any(s in path.parents for s in SKIP):
            continue
        if path.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
            continue
        info = probe(path)
        size = path.stat().st_size
        scale = scale_filter(path, info["width"], info["height"])
        is_png = info["codec_name"] == "png"

        if is_png and size > PNG_TO_JPEG_MIN_BYTES and not uses_transparency(path):
            target, as_jpeg, action = path.with_suffix(".jpg"), True, "PNG -> JPEG"
            if target.exists():
                print(f"skip {path.relative_to(ROOT)}: {target.name} already exists")
                continue
        elif is_png:
            if not scale:
                continue
            target, as_jpeg, action = path, False, "resize PNG"
        else:
            if not scale and size <= PNG_TO_JPEG_MIN_BYTES:
                continue
            target, as_jpeg, action = path, True, "re-encode JPEG"

        tmp = path.with_name(path.stem + ".tmp" + (".jpg" if as_jpeg else ".png"))
        encode(path, tmp, scale, as_jpeg)
        new_size = tmp.stat().st_size
        if new_size >= size:
            remove(tmp)
            continue
        saved += size - new_size
        print(f"{action}: {path.relative_to(ROOT)}  {size // 1024} KB -> {new_size // 1024} KB"
              + (f"  ({info['width']}x{info['height']} resized)" if scale else ""))
        if not apply:
            remove(tmp)
            continue
        if target != path:
            remove(path)
            update_references(path, target)
        tmp.replace(target)
    print(f"\n{'Saved' if apply else 'Would save'} {saved // 1024 // 1024} MB")


if __name__ == "__main__":
    main(apply="--apply" in sys.argv)
