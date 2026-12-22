# Map style sheet

This is how a generated map should look so it sits next to Spalose's hand-drawn maps without standing out. The generator writes exact geometry (walkable area, walls, steps, water, height); this page says how to ink it.

It is a first draft for Spalose to correct. Every value is in [`tokens.json`](../../assets/style/tokens.json), which is what the scripts read. Values marked **guess** are mine; the rest I measured off `addons/remapster/img/maps` with [`measure.py`](../../tools/style/measure.py) (output in [`measured.json`](../../assets/style/measured.json)) or took from the ornament theme. The sheet [`preview.png`](../../assets/style/preview.png) shows all of it next to crops of the real maps.

## Scale

The hand-drawn maps are 2048 px, and so is everything here: all sizes are **px at 2048**, what you see when you open a PNG. The agents draw in these px, with the stroke classes `rm-s-<name>`. (The finished `map.svg` keeps the game's 512 space; `compose` converts, and swaps each `rm-s-` class for its twin there.)

## Line weights

| line | width | colour | cap, join | used for |
|---|---|---|---|---|
| wall | 4 px (3-5 with wobble) | ink `#432206` | round, round | edge of the walkable area in fields and dungeons, coasts |
| wall_built | 3 px | ink | square, miter | edge of the walkable area in towns |
| step | 2 px | ink | round, round | steps and ledges inside the walkable area, stair treads |
| building | 3 px | ink | square, miter | building outlines |
| water_edge | 2 px at 60% | ink | round, round | water inside the walkable area (ponds, the Bastok river); open sea has no outline of its own, its coast is a wall (**guess**) |
| decoration | 2 px | ink_deco `#7e522e` | round, round | tufts, hills, mountain outlines |
| detail | 1.5 px | ink_deco | round, round | fine lines inside stencils |
| grid | 2 px | grid `#ae8259` | butt | the lettered grid |
| leader | 2 px | label `#6e4523` | butt | label leader lines |
| trail | 2 px dashed 7/5, 60% | ink_deco | butt | dashed trails: two dashed lines 8 px apart over a paper band (Yuhtunga, Western Altepa) |

How I measured: dark runs across the lines in fixed boxes. Castle Oztroja's walls are 4 px in 70% of the runs; Southern San d'Oria's walls and building outlines are mostly 3 px; leaders and grid lines are 2 px in 97% of runs. Field coasts (Valkurm Dunes) spread from 2 to 6 px, most often 3-4 px, because they are drawn by hand.

Every ink line carries a soft shadow 1 px right and 2 px down, blurred 2 px, at 35% (filter `rm-ink-shadow`). It is what makes the lines look printed into the paper rather than drawn on top.

### Wobble

Only natural edges wobble: the class `wall`, for edges on rock, sand, grass or snow. Built walls (`wall_built`, on brick, tile or planks), buildings, grid and leaders stay as drawn; the art draws those with a ruler.

- Offset the line sideways by smooth noise: amplitude 1.2 px, wavelength about 24 px.
- Vary the width between 3 and 5 px with a second, slower noise (wavelength about 60 px).
- Draw the result as a filled outline, not a stroke, since SVG strokes have one width.
- Seed the noise from the zone and map number so a regenerated map wobbles the same way.
- Bake it into the path. No SVG displacement filters: they are slow and cannot be edited.

`build.py` has a 40-line reference version (`wobble_path`) that the preview uses. The numbers are **by eye**.

## Palette

Measured colours are the median of a box of the art; ink colours are the median of the darkest 4% of a box (the cores of the strokes). Washes on the art are see-through, so the tokens store a colour and an opacity that give the measured colour over the paper.

| token | value | on paper | where measured |
|---|---|---|---|
| paper | `#edd08e` | | Oztroja, West Ronfaure, S. San d'Oria, empty paper |
| floor_built | `#f1daa4` | | Oztroja hall, Victory Square |
| floor_field | `#f0d396` | | Valkurm Dunes, centre of the walkable area |
| edge_glow | `#926332` at 0.8 | `#a47944` at the wall | Beaucedine Glacier, Bibiki Bay |
| ink | `#432206` | | Oztroja walls (Valkurm coast: `#4e2209`) |
| ink_deco | `#7e522e` | | Mount Yuhtunga outlines |
| water | `#8f8c62` at 0.5 | `#beae78` | Sea of Zafmlug, Bibiki Bay, Gugru Blue |
| water_city | `#8f8c62` at 0.35 | `#cbbb88` | Bastok Markets |
| water_line | `#5f6a4c` | | **guess** (the art draws no ripples) |
| pond | `#879a52` at 0.5 | `#bab570` | Knightwell |
| vegetation | `#8dae7a` at 0.5 | `#bdbf84` | Dhalmel Farm |
| tree | `#805c2e` at 0.85 | | West Ronfaure trees |
| palm | `#4e2208` | | Valkurm Dunes palms |
| canopy | `#d1ac64` | | Yuhtunga Jungle canopy |
| mountain_wash | `#856438` at 0.5 | `#b99a63` | Mount Yuhtunga, shadow side |
| rock | `#c9ad7c` | | **guess** |
| building | `#e8c058` | | Windurst Woods, S. San d'Oria: only the buildings the game map fills. Many it draws as an ink outline with its inner shapes (`rm-s-building`, no fill), as Bastok Markets' Metalworks |
| snow | `#f6ecd4` | | **guess**: Beaucedine uses the ordinary field fill |
| sand | `#e6c27c` | | **guess**: Altepa uses the ordinary field fill |
| lava | `#b5482a` at 0.7 | | **guess**: no hand-drawn map has lava |
| crystal | `#a9bcc4` | | **guess**: no hand-drawn map has crystals |
| grid | `#ae8259` | | Oztroja grid |
| compass | `#895d2c` | | Oztroja compass |
| compass_light | `#c9a46a` | | **guess** |

Label colours come unchanged from the ornament theme ([`../ornaments/examples/theme-default.json`](../ornaments/examples/theme-default.json)) so the two files agree: label `#6e4523`, label_light `#977a54`, label_exit_field `#9c4c36`, label_residential `#5d5477`, one_way `#9c2f2a`. My own sampling lands within 18 levels of each channel (for example `#7c502a` against `#6e4523` for dark labels); the two scripts pick letter pixels differently.

Paper per theme, measured: shadowreign `#dac8a1`, abyssea `#d5a886`, dynamis `#ae957e`, escha `#ccc3af`. Walk of Echoes has a painting under it and no single paper colour.

What surprised me: the maps are nearly monochrome. Snowfields, deserts and grassland all get the same ochre floor; only water, ponds, farms and gold buildings add colour; a building the game map draws as an outline stays an outline. I kept it that way and gave snow, sand and lava tokens only so the generator has somewhere to put them if Spalose wants them.

## Fills and hatching

- **Walkable area, towns, dungeons, interiors.** Flat `floor_built`, no glow.
- **Walkable area, fields.** `floor_field` with an ochre band inside the edge, about 20 px wide, fading inward (filter `rm-edge-glow`). This band is the strongest part of the field look; Beaucedine and Bibiki Bay show it best. The width is **by eye**.
- **Sea and lakes.** Plain wash, no lines. Where the wash meets open paper (outside the map) its edge is blurred about 12 px (`rm-soft-edge`); where it meets a coast the coast line covers it.
- **Ponds, farms.** Small green washes; ponds get a `water_edge` line.
- **Cliffs.** The wall line on top, with `cliff-edge` ticks repeated every 32 px along it on the downhill side. The art itself marks cliffs only with the thick edge and the glow, so the ticks are optional.
- **Mountains.** Single peaks and ranges use the `mountain` and `hill` stencils, which match the art (Mount Yuhtunga, Bibiki Bay, Buburimu). For large relief outside the walkable area there is a hachure pattern, `rm-hatch-mountain`.
- **Forest.** Scatter `tree`, `conifer`, `canopy` or `palm` stencils at 30-60 px spacing with small random size (90-110%) and no rotation. `rm-hatch-forest` is a fallback.
- **Water lines.** `rm-hatch-water` exists for monochrome prints and is off by default.

Patterns are in px; each has a `-m` twin for the finished map (`fill="url(#rm-hatch-water-m)"`).

## Shading

The generator shades from its height maps. Everything here sits in the `shading` layer, multiplied (`mix-blend-mode: multiply`) over the walkable fill and clipped to the drawn floor. Every value is a **guess** (map generator spec v2, section 10); set an opacity to 0 to turn a part off.

**Height tone**, every map. The main floor (the street most of the map stands on) keeps the plain floor colour. Floors below it are tinted toward `shading.height.low` (`#5a3a1a`) at 35% opacity, down to the scale's low end; floors above it are lightened toward `shading.height.light` (white) at up to `light_opacity` (0.6), up to its high end. The scale runs over the map's own walkable heights, from the 5th to the 95th percentile, but over at least `min_range` (120 yalm, Beaucedine Glacier's), so a map with little height keeps nearly one colour. The same height step means the same change above and below, unless the cartographer set the scale's ends or its main floor.
- Towns and dungeons: each area between the drawn walls gets one flat tone from its median height, in 5 bands. The tone edges are the drawn walls. Stairs get a ramp between the two tones they join. An area that still spans more than one band (a long ramp) is banded inside.
- Fields: 12 bands, which read as a smooth gradient.

This replaces the earlier rule that towns are flat: the hand-drawn Lower Jeuno looks flat, the later hand-drawn maps do not.

There is no drop shadow: the owner removed it on 2026-12-17.

**Hillshade**, fields only:
- Light from the north-west, azimuth 315°, altitude 45°, as on old maps.
- 18% opacity: shadow `#5a3a1a`, lit slopes `#fff6dc`, flat ground white (no change).
- Stencils use the same light: shadow facets face south-east (rock, mountain, hut, crystal, the compass's dark halves face clockwise).

## Labels

Fonts: the art's lettering is a semibold old-style serif. The closest free faces I found are **Crimson Pro** (600 for names, 500 italic for regions, streets, doors and water) and **Uncial Antiqua** for sea names. Both are OFL and on Google Fonts. The runtime theme names Constantia; I don't know the art's real face (**guess**). The handwriting face is unknown.

Sizes are the ornament theme's, measured from OCR boxes on the art:

| label | font | size |
|---|---|---|
| zone title (banner) | serif, capitals | 38 px |
| nation header | serif, capitals | 52 px |
| exit | serif | 42 px; sublabel "(Map #2)" 28 px |
| exit in a town, town side | serif | 48 px |
| area, street, square | serif italic | 34 px |
| building callout | serif | 34 px |
| region, outpost | serif italic, label_light | 30 px |
| door, gate | serif italic, label_light | 28 px |
| river, lake | serif italic, label_light | 30 px |
| sea, bay, strait | uncial, capitals, letter spacing 1.2 em, label_light | 32 px |
| grid letters | serif, grid colour | 24 px |

Write capitals into the text itself. rsvg and Inkscape ignore CSS `text-transform`.

Placement rules, from the [ornament survey](../ornaments/survey.md):

- Exit labels sit about 194 px out from the exit, along the exit direction, with a thin arrow between the corridor end and the text. Town exits to fields and dungeons are red (`label_exit_field`); Mog House exits say "Residential Area" in blue.
- Building callouts stack in tidy columns beside the town, each with a leader that runs level and bends once into the building.
- Streets and squares sit inside the geometry, rotated along the street when the street is not level.
- Region names have no leader and sit inside or beside their area. Sea names spread over two or three lines and follow the coast.
- Labels never cross a wall line; leaders may.
- Labels have no halo. They share the ink shadow.

## Layers

Order, bottom to top, with the ids the generator writes:

| id | owner | holds |
|---|---|---|
| `paper` | generated | parchment, torn or clean edge |
| `water` | both | washes, water edges, ripples, waterfalls, under the floor; faded out where it is open (no floor and no drawn line at its edge) |
| `terrain` | both | walkable fill with glow, snow, sand, lava, vegetation; the light part of the height tone |
| `shading` | generated | height tone, hillshade (multiply, over the fill) |
| `walls` | both | thick walkable edge; `walls.art` for walls you redraw |
| `steps` | both | thin step and ledge lines, stairs, ladders |
| `buildings` | both | buildings, towers, huts, doors, bridges |
| `decorations` | both | trees, tufts, rocks, mountains, dunes, cliff ticks |
| `grid` | generated | grid lines, over the art and under the text, as on the hand-drawn maps |
| `labels` | both | text ornaments from the map's `ornaments.json` |
| `ornaments` | both | banner, compass, floor stack, legend, nation header |

The POC's `walkable` group becomes the walkable fill inside `terrain`; its `walls` and `water` keep their names.

**Generated and hand-made stay apart.** Each layer is an Inkscape layer, `<g id="walls" inkscape:groupmode="layer">`, holding up to two sublayers:

- `<g id="walls.gen">`: the generator deletes and rewrites it on every run. Edits made here are lost.
- `<g id="walls.art">`: Spalose's. The generator copies it through unchanged and never writes into it. It sits above `.gen`.

Layers marked "generated" only have `.gen`. To change a generated label or ornament, use the overrides in the map's ornament file. To replace a piece of generated geometry, draw the new one in `.art`; until question 11 in the [README](README.md) is settled, hide the generated original by listing its id under `hidden` in `zones/<zone>/<id>/settings.json`. To change how every map looks, edit `tokens.json` or a stencil instead.

Map geometry takes its look from classes, so a token change restyles every map on the next build without touching the paths.

## Stencils

One file per stencil in [`../../assets/stencils/`](../../assets/stencils/), each holding a single `<symbol id="rm-<name>">`, plus `stencils.svg` with all of them, the patterns and the filters. `patterns.svg` holds the hatching patterns.

- The symbol's `viewBox` is `0 0 w h` in px at 2048: the size it is drawn at on a 2048 map.
- `rm:anchor="x y"` is the point that lands on the map position: the foot of a tree, the centre of a building, the start of a cliff segment, the centre of the compass. `tokens.json` repeats size and anchor, and `build.py` stops if they disagree.
- Colours come only from classes (`rm-f-tree`, `rm-s-detail`, `rm-c-ink`...). No colour is written in a stencil, so a palette change in the tokens reaches every stencil.
- North is up, light from the north-west. Bridges and cliff segments lie along x and are rotated by the generator.

Place one like this, at its size, with its anchor on the point (px, py):

```xml
<use href="#rm-tree" x="{px - 22}" y="{py - 50}" width="44" height="52"/>
```

| stencil | seen on | | stencil | seen on |
|---|---|---|---|---|
| tree | West Ronfaure | | building | S. San d'Oria, Windurst Woods |
| conifer | not in the art | | tower | Beaucedine (Pso'Xja entrances) |
| palm | Valkurm Dunes | | hut | not in the art |
| canopy | Yuhtunga Jungle | | stairs | S. San d'Oria, Bastok Markets |
| tuft | Yuhtunga Jungle | | ladder | not in the art |
| rock | not in the art | | door | S. San d'Oria gates, West Ronfaure |
| mountain | Mount Yuhtunga, Mount Zhayolm | | bridge | Bastok Markets, West Ronfaure |
| hill | Bibiki Bay, Buburimu | | ripple | not in the art |
| cliff-edge | not in the art | | waterfall | Gemini Falls (drawn as a stream) |
| dune | Valkurm Dunes | | crystal | not in the art |
| compass | every map | | | |

The map draws no stairs, ladder or door stencil (2026-12-19). Their files stay here; the roles' folders leave them out, and their symbols in `stencils.svg`.

No hand-drawn map has a scale bar, so there is no stencil for one.
