"""Turn web exports into this collection's photos.

Writes static/photos/<id>-{400,1000,2000}.webp (ICC profile and metadata kept), static/photos/<id>-og.jpg
(1200px, for link previews: some apps don't show WebP previews) and data/photos.json (the manifest the
hugo-photography theme reads). Each export folder is a story (STORIES below).

Usage: python3 scripts/prepare.py [exports dir]      (default: ~/Pictures/Exports/gallery-2026)
Existing images are kept; delete one to regenerate it. Needs ImageMagick (magick).
"""
import json
import subprocess
import sys
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "~/Pictures/Exports/gallery-2026").expanduser()
SITE = Path(__file__).resolve().parent.parent
OUT = SITE / "static" / "photos"
SIZES = (400, 1000, 2000)
OG = 1200
STORIES = {  # export folder -> story id (= the content section, content/<id>/_index.md)
    "Sidewalk": "sidewalk",
    "Buildings": "buildings",
    "In-passing": "in-passing",
}


def magick(*args: str) -> str:
    return subprocess.run(["magick", *args], check=True, capture_output=True, text=True).stdout


OUT.mkdir(parents=True, exist_ok=True)
stories = {}
for folder, sid in STORIES.items():
    jpgs = sorted(p for p in SRC.rglob("*.JPG") if p.parent.name == folder and not p.name.startswith("._"))
    photos = []
    for jpg in jpgs:
        name = jpg.stem                                    # DSC_1837
        pid = f"{sid}-{name}"                              # colomos-DSC_1837: file names
        slug = f"{sid}-{name.split('_')[-1]}"              # colomos-1837: the photo's page, stable across reorders
        w, h = map(int, magick("identify", "-format", "%w %h", str(jpg)).split())
        color = magick(str(jpg), "-resize", "1x1!", "-format", "#%[hex:p{0,0}]", "info:")[:7]
        for s in SIZES:
            dest = OUT / f"{pid}-{s}.webp"
            if not dest.exists():
                magick(str(jpg), "-resize", f"{s}x{s}>", "-quality", "86", str(dest))
        og = OUT / f"{pid}-og.jpg"
        if not og.exists():
            magick(str(jpg), "-resize", f"{OG}x{OG}>", "-quality", "82", str(og))
        ow, oh = (OG, round(h * OG / w)) if w >= h else (round(w * OG / h), OG)
        photos.append({"id": pid, "name": name, "slug": slug, "w": w, "h": h, "color": color, "og": [ow, oh]})
        print(f"{slug:14} {w}x{h}  {color}")
    stories[sid] = {"photos": photos}

(SITE / "data" / "photos.json").write_text(json.dumps({"sizes": SIZES, "stories": stories}, indent=1) + "\n")
print(f"{sum(len(s['photos']) for s in stories.values())} photos in {len(stories)} stories")
