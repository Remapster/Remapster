# Assets

| folder | what it is |
|---|---|
| `stencils/` | One SVG per stencil, `patterns.svg`, and `stencils.svg` with everything (generated). |
| `ornaments/` | `title.svg`, the shape of a map's title: scroll, map line and levels. Edit it in Inkscape and keep the ids; the file says what each is for (docs/mapgen/SPEC.md, section 43). `compass.svg`, the compass, in the same way (section 45). `sign.svg`, the bracket at a way into another zone and the piece of way in its box (section 57). |
| `edge/` | `torn.svg`, the outline of the torn edge, one path traced from Spalose's margins. `mg compose` ends every map there but the towns' (docs/mapgen/SPEC.md, section 49). |
| `paper/` | `sheet.webp`, the paper sheet: Spalose's old paper without its grid, and what `map.svg` links to, two pictures of it for each theme, made with `./mgpy tools/style/paper.py` (docs/mapgen/SPEC.md, section 47). |
| `markers/` | `chest.png` and `coffer.png`, the first addon's markers. The target `bg-wiki` draws them on its maps; the new addon shows neither. |
| `targets/` | What a finished map is made into for one use of it, one file for each: `addon.json`, `bg-wiki.json` and `dat.json` (docs/mapgen/SPEC.md, sections 56 and 59). |
| `datpack/` | `README.txt`, the page for players in the DAT pack ([docs/dat-pack.md](../docs/dat-pack.md)). |
| `packs/` | `png.txt` and `svg.txt`, the `README.txt` of the PNG pack and the SVG pack (docs/mapgen/SPEC.md, section 61). |
| `style/` | The map style as data: `tokens.json` is the one to edit; `tokens.css`, the preview sheet and the two stencil galleries are built from it with `./mgpy tools/style/build.py --png`. `measured.json` is what `tools/style/measure.py` read off the art. The rules in words: [`docs/style/`](../docs/style/README.md). |
| `examples/style/`, `examples/ornaments/` | Crops of the hand-drawn maps, for people. mapgen's agents never get them: its guards name `assets/examples`. |

`paper/` and `markers/` are under [the licence of the art](../ART-LICENCE.md). `stencils/`, `ornaments/`, `edge/`, `targets/`, `examples/` and `style/` are under the licence of the code, the last two also where they show parts of the hand-drawn maps. So are the pictures of ships in the theme `paper`, as they are made from the stencils.
