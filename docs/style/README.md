# Map style: stencils and style sheet

Remapster's maps are SVG maps generated from the game's own data. Scripts produce the exact shapes; this folder and `assets/style/` say how to ink them so they look like Spalose's parchment maps. It is a draft for Spalose to edit. The addon reads none of these files itself: mapgen and the tools in `tools/addon` do.

| file | what it is |
|---|---|
| [`preview.png`](../../assets/style/preview.png) | **Look at this first.** Every colour, line weight, fill, pattern, label size and stencil on one sheet, next to crops of the hand-drawn maps. |
| [style guide](../../.claude/skills/remapster-style-guide/index.html) | How a finished map looks: every rule with a drawing, and the list of the classes. HTML pages, edited by hand; open them in a browser. [`guide.py`](../../tools/style/guide.py) checks them against the tokens, makes the picture sheets the roles look at, and packs the whole into one file to send around (`--one`). |
| [`style-sheet.md`](style-sheet.md) | Where the values come from: line weights, palette, fills, shading, labels, layers, stencils. The rules on how a map looks are in the [style guide](../../.claude/skills/remapster-style-guide/index.html). |
| [`tokens.json`](../../assets/style/tokens.json) | The same rules as data. Scripts read this; it is the one place to change a value. |
| [`tokens.css`](../../assets/style/tokens.css) | CSS classes built from the tokens (`rm-s-*`, `rm-m-*`, `rm-f-*`, `rm-c-*`, `rm-t-*`, `rm-mt-*`). Generated. |
| [`../../assets/stencils/`](../../assets/stencils/) | One SVG per stencil (tree, palm, compass...), `patterns.svg` for hatching, and `stencils.svg` with everything (generated). |
| [`preview.svg`](../../assets/style/preview.svg) | Source of the preview. Generated. |
| [`build.py`](../../tools/style/build.py) | Rebuilds `tokens.css`, the style block in every stencil, `title.svg` and `compass.svg`, `stencils.svg`, the stencil galleries and the preview. Where the hand-drawn maps are there, also the reference crops in `assets/examples/style/`. |
| [`measure.py`](../../tools/style/measure.py), [`measured.json`](../../assets/style/measured.json) | How the colours and line widths were measured off `addons/remapster/img/maps`, which is not in this repository, and the result. |

## What to look at first

1. `preview.png`, top to bottom. The reference crops at the top are the real art; everything below should feel like it belongs on the same paper.
2. The stencils at the bottom of the sheet, each next to a crop of where the art uses it. The ones without a crop are not in the art at all, and I drew them to match.
3. The open questions below. They are the places I guessed.

## Editing in Inkscape

**Colours, line widths, fonts, sizes.** Change them in `tokens.json` (any text editor), then rebuild. Don't recolour a stencil in Inkscape: the colour would be written into that one file, and the next palette change would miss it.

**A stencil's shape.** Open `assets/stencils/<name>.svg`. The drawing you see is a clone (`<use>`) of the symbol, so edit the symbol itself:

1. Select the drawing and Edit > Clone > Unlink Clone (Shift+Alt+D). It becomes an ordinary group with the same paths and classes (tested with Inkscape 1.4).
2. Redraw it as you like.
3. Object > Objects to Symbol on the group. In Edit > XML Editor (Ctrl+Shift+X), delete the old `<symbol id="rm-...">`, then give the new symbol the id `rm-<name>`, `viewBox="0 0 w h"` and `rm:anchor="x y"` copied from the old one. The build checks all three.

For a small tweak (moving one point, changing a class), editing the symbol's attributes directly in the XML Editor is quicker.

Keep the classes on the paths (`rm-f-tree`, `rm-s-detail`...); they are what ties the colours to the tokens. Keep the viewBox: it is the size in px on a 2048 map. If you change the size or anchor, change `stencils.<name>` in `tokens.json` to match.

**A new stencil.** Copy the closest file, rename it and its symbol id, draw, and add an entry under `stencils` in `tokens.json`, with `use` (when to use it, in a few words) and `gallery`: `common` with a `group` shows it in the gallery, [`stencil-gallery-1.png`](../../assets/style/stencil-gallery-1.png) and [`-2.png`](../../assets/style/stencil-gallery-2.png), which the decorator and the reviewer get; `specialized`, for one map or a few named ones, leaves it in their folder only; `none` is for one that no role draws. The build stops where the mark is missing. With `zones` the map editor offers it on those zones' maps only.

**Using the stencils while drawing maps.** Copy `assets/stencils/stencils.svg` into Inkscape's symbols folder (Edit > Preferences > System shows where; on Linux `~/.config/inkscape/symbols/`). They then show in Object > Symbols (Ctrl+Shift+Y) and can be dragged onto a map.

**Layers.** In a generated map, draw only in the `.art` sublayers (`walls.art`, `decorations.art`...). The generator rewrites every `.gen` sublayer on each run. See [Layers](style-sheet.md#layers).

## Rebuilding

From the repo root. `mgpy` brings the Python packages that it needs:

```
./mgpy tools/style/build.py --png
```

`--png` renders `preview.png` with `rsvg-convert`. The preview uses Crimson Pro and Uncial Antiqua (free, from Google Fonts); install them first or the labels fall back to another serif. The build stops with a message if a stencil and the tokens disagree.

`python3 -I tools/style/measure.py` re-measures the art and prints JSON; `--crops DIR` saves each sample box so you can check what it measured. It needs the hand-drawn maps, which are not in this repository.

## Changes for Spalose

Things the map generator changed in this folder. Each one is yours to accept or undo.

- **`walls.art`** (build step 4 of the map generator, decided by the owner as Q12 of `docs/mapgen/SPEC-v1.md`). The `walls` layer now has an `.art` sublayer like the other hand-editable layers, so you can redraw a wall by hand. `tokens.json` marks `walls` as `both` and the layer table in the style sheet says so. A redrawn wall does not hide the generated one by itself: list the generated element's id under `hidden` in `zones/<zone>/<id>/settings.json` (open question 11 below).
- **Height shading** (build step 5 of the map generator, section 10 of `docs/mapgen/SPEC.md`). This changes the rule that towns are flat. Your Lower Jeuno predates your height details and looks flat; your later maps do not. The generator now tints every floor from dark to light as it rises, multiplied over the floor fill:
  - In towns and dungeons, each area between the drawn walls gets one flat tone from its median height, in 5 bands, and stairs get a ramp between the two tones they join. Fields got 12 bands, to read as a smooth gradient. Since 2026-12-23 the light in the open follows the height without steps, and since 2026-12-19 stairs have no ramp.
  - New tokens, all guesses to tune on Lower Jeuno: `shading.height` (`low` #5a3a1a, `high` #ffffff, `bands_town` 5, `bands_field` 12, `opacity` 0.35).
  - The drop shadow under steep falls is gone again, with its tokens (the owner's decision of 2026-12-17): the height tone alone tells levels apart. Since 2026-12-23 there is a soft shadow at the foot of every drop (H-06, Spalose).
  - The `shading` layer moved from under `terrain` to just above it, so the tone multiplies over the floor fill instead of hiding under it. The hillshade (fields) moves with it.
- **Water under the floor, and a fade** (section 23 of `docs/mapgen/SPEC.md`, decided by the owner on 2026-12-16). The `water` layer moved from above `shading` to just above `paper`, under `terrain`, so the floor and walkways lie over the water as in your harbour maps. Water that runs off into open sea fades out over `fills.water.fade_px` (64 px at 2048, a guess) along every edge that does not touch the floor, like the sea in your art. Since 2026-12-25 the open sea has a fade of its own, `fills.water.sea`: full colour at the coast, and gone by about 380 px from it.
- **Height tone from the main floor** (same section). The street now keeps the plain floor colour; higher floors are lighter and lower floors darker. Lightening needs a new colour, `shading.height.light` (#ffffff at `light_opacity` 0.6, a guess), drawn in `terrain` because the multiplied `shading` layer can only darken. Southern San d'Oria's street was dark before this; it is plain now.
- **A least scale for the height tone** (same section, the owner's decision of 2026-12-21). `shading.height.min_range`, 120 yalm, is Beaucedine Glacier's height: a map with less no longer runs through all the tones. `min_side` (0.25, a guess) is the least share of it for one side of the main floor.
- **`rm-mt-*` label classes.** `build.py` now also writes each label class in map units (`rm-mt-exit` is `rm-t-exit` at a quarter of the size), for text inside the 512 viewBox of a generated map. The `rm-t-*` classes are unchanged.

## Open questions for Spalose

Things I guessed. Most are a value in `tokens.json` marked `"source": "guess"` or `"by eye"`.

1. **Fonts.** What are the label, banner and sea-name faces? I matched Crimson Pro (semibold) and Uncial Antiqua by eye. And the handwriting face for notes?
2. **Hillshade.** The art has none. I set a faint one (18%, light from the north-west) for fields only. Keep it, change the strength, or drop it? *Drop it (Spalose, 2026-12-23): H-03 in the style guide. Taken out.*
3. **Snow, sand, lava.** The art uses the same ochre floor in snow and desert zones, and no map shows lava. Should generated maps add colour for these, or stay monochrome like the art?
4. **Edge glow width.** About 20 px by eye. Is there a set width, and does it change between zones (Valkurm has almost none, Beaucedine a lot)? *90 px, narrower in caves (Spalose, 2026-12-23): `ground_edge`.*
5. **Wobble.** 1.2 px offset, 3-5 px width, by eye. Too much, too little? *Too much (Spalose, 2026-12-23): now 0.6 px, and 2.25 to 3 px wide.*
6. **Ink shadow.** I read a soft shadow down and to the right under lines and labels. Is that a layer effect you use, and with what offset and blur?
7. **Water edges.** Ponds have a thin dark edge, open sea none. Is 2 px at 60% right for ponds and rivers? Ripple colour `#5f6a4c` is invented.
8. **Stencils not in the art:** conifer, rock, cliff-edge ticks, hut, ladder, ripple, crystal. Wanted at all, and if so, how should they look?
9. **Compass light half.** The lit side of the compass points is `#c9a46a`, a guess.
10. **Hatching.** The art uses washes, not hatching. Are the water, cliff, mountain and forest patterns useful (for print, or as a base you paint over), or should they go?
11. **Hiding generated geometry.** If you redraw part of a generated map in an `.art` layer, how should the generated original be hidden? Options: a list of hidden ids in the map's ornament file, or the generator noticing that you deleted a `.gen` element and remembering it. The owner and you should pick.
12. **Label colours.** I took them from the ornament theme. My own sampling is within 18 levels per channel. If you have the exact values, they go in one place: `tokens.json`.
13. **Height tone.** Do you want it at all? If so, how strong, and how many bands in towns? See "Height shading" above.
