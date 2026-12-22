# gallery-2026

The first gallery collection: Urban 5★ portrait photos with a person in them (13, the story Sidewalk). Urban and artistic stories of 2026.
Uses the [hugo-photography-gallery-1](https://github.com/FabioSol/hugo-photography-gallery-1) theme (Rooms).

## Content

- `content/_index.md`: entrance text. `content/<story>/_index.md`: title, date, order, `notes` and `walls`.
- `data/photos.json` + `static/photos/`: made by `scripts/prepare.py` from web exports (JPEG q75, sRGB, 2000px).
  Each export folder is a story (`STORIES` in the script).

## Run

```sh
python3 scripts/prepare.py ~/Pictures/Exports/gallery-2026   # after exporting
hugo server
```

After `prepare.py`, restart `hugo server`: it doesn't regenerate the per-photo pages when `data/photos.json` changes
(a full `hugo` build, like the GitHub one, always does).

Published at https://photography.fabiosol.com/gallery-2026/ (GitHub Pages; the user site FabioSol.github.io holds photography.fabiosol.com).
`hugo server` uses the theme folders next to this one (`config/development/hugo.toml`); the GitHub build uses the
published theme modules.
