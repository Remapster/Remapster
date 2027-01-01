# Map style sheet

The measurements behind the look of a generated map: line widths, colours, fonts, shading values, layers and stencils, and how they become tokens. **The rules on how a map looks are in the style guide**, [`.claude/skills/remapster-style-guide/`](../../.claude/skills/remapster-style-guide/index.html); no role reads this page.

It is a first draft for Spalose to correct. Every value is in [`tokens.json`](../../assets/style/tokens.json), which is what the scripts read. Values marked **guess** are mine; the rest I measured off `addons/remapster/img/maps` with [`measure.py`](../../tools/style/measure.py) (output in [`measured.json`](../../assets/style/measured.json)) or took from the ornament theme. The sheet [`preview.png`](../../assets/style/preview.png) shows all of it next to crops of the real maps.

## Scale

The hand-drawn maps are 2048 px, and so is everything here: all sizes are **px at 2048**, what you see when you open a PNG. The agents draw in these px, with the stroke classes `rm-s-<name>`. (The finished `map.svg` keeps the game's 512 space; `compose` converts, and swaps each `rm-s-` class for its twin there.)

## Line weights

| line | width | colour | cap, join | used for |
|---|---|---|---|---|
| wall | 3 px (2.25-3 with wobble) | ink `#432206` | round, round | edges on natural ground, the outline of the land |
| wall_built | 3 px | ink | square, miter | edges on laid floor |
| step | 2 px | ink | round, round | the outline of a few symbols |
| stair | 1.5 px, 25 % | ink | butt, round | one line per tread (Spalose, 2026-12-23) |
| slope | 2 px, 40% | ink | round, round | an arch north of a round hillock, in the open, none on long slopes; thin at both ends (Spalose, 2026-12-23) |
| wood | 1.5 px, 50% | ink_deco | round, round | the outline of a wood, never on a finished map: compose fills it with trees (L-07; Spalose, 2026-12-23) |
| room | 2.5 px (Spalose, 2026-12-23) | ink | butt, miter | outlines of rooms |
| room_below | 2.5 px, 75 %, dashes 5 and gaps 3 | ink | butt, round | the lower of two rooms one above the other, only where it lies under the upper one (Spalose, 2026-12-23) |
| building | 2.5 px (Spalose, 2026-12-23) | ink | square, miter | building outlines |
| water_edge | 2 px at 60% | ink | round, round | water inside the walkable area (ponds); the coast of a sea, or of a river that runs off the map, is a wall, whoever drew it (Spalose, 2026-12-23), and its man-made banks are `wall_built` |
| decoration | 2 px | ink_deco `#7e522e` | round, round | tufts, hills, mountain outlines |
| detail | 2 px (Spalose, 2026-12-23) | ink_deco | round, round | fine lines inside buildings and stencils |
| grid | 2 px, multiplied (Spalose, 2026-12-23) | grid_shade `#d9d0bb` | butt | the grid |
| ruler | 2 px, multiplied (Akaden, 2026-12-24) | ruler_line `#b0888a` | butt | the ruler, the grid's outer line, the lines in the margin |
| leader | 2 px | label `#6e4523` | butt | label leader lines |
| trail | 2 px dashed 5/3, 60% | ink_deco | butt | the two sides of a covered way, and any other covered edge. Measured on trails (Yuhtunga, Western Altepa: two lines 8 px apart over a paper band); a road in the open is now a soft band of `road` instead |
| jump | 6 px, multiplied, 50 %, dashes 12.6 and gaps 6.9 | one_way `#9c2f2a` | butt, round | the line of a jump between two places (E-13; Spalose, 2026-12-30), with a light glow, `jumps` in the tokens |
| barrier | 1.25 px, round a fill of barrier `#94452e`, 4 px wide | ink | butt | the bar across a way that a barrier always closes (E-15; Akaden, 2026-12-31) |

How I measured: dark runs across the lines in fixed boxes. Castle Oztroja's walls are 4 px in 70% of the runs; Southern San d'Oria's walls and building outlines are mostly 3 px; leaders and grid lines are 2 px in 97% of runs. Field coasts (Valkurm Dunes) spread from 2 to 6 px, most often 3-4 px, because they are drawn by hand. Since 2026-12-23 natural walls are one step thinner than measured (Spalose).

Every ink line carries a soft shadow 1 px right and 2 px down, blurred 2 px, at 35% (filter `rm-ink-shadow`). It is what makes the lines look printed into the paper rather than drawn on top.

### Wobble

Only natural edges wobble: the class `wall`, for edges on rock, sand, grass or snow. Built walls (`wall_built`, on brick, tile or planks), buildings, grid and leaders stay as drawn; the art draws those with a ruler.

- Offset the line sideways by smooth noise: amplitude 0.6 px, wavelength about 48 px, half as far and half as often as before (Spalose, 2026-12-23).
- Vary the width between 2.25 and 3 px, never outside but at tapered ends, with a second, slower noise (wavelength about 60 px). Spalose, 2026-12-23.
- Round the corners: even the line out over about 2 px (`corner_px`). It stays within about 1.5 px of the drawn one.
- Draw the result as a filled outline, not a stroke, since SVG strokes have one width.
- Seed the noise from the zone and map number so a regenerated map wobbles the same way.
- Bake it into the path. No SVG displacement filters: they are slow and cannot be edited.

The preview uses the same code (`draw.wobble_d`). The shift and `corner_px` are **by eye**.

## Palette

Measured colours are the median of a box of the art; ink colours are the median of the darkest 4% of a box (the cores of the strokes). Washes on the art are see-through, so the tokens store a colour and an opacity that give the measured colour over the paper.

| token | value | on paper | where measured |
|---|---|---|---|
| paper | `#edd08e` | | Oztroja, West Ronfaure, S. San d'Oria, empty paper |
| floor_built | `#f1daa4` | | Oztroja hall, Victory Square |
| floor_field | `#eac883` | | Spalose, 2026-12-23, after Rolanberry Fields; Valkurm Dunes measured `#f0d396` |
| floor_edge | `#e3bd73` | | the same, at the wall |
| road | `#f5e1b1` | | roads in the open (Spalose, 2026-12-23: brighter than laid floor) |
| pit | `#926332` at 0.8 | `#a57b49` | the pits of our Korroloka Tunnel (Spalose, 2026-12-26) |
| edge_glow | `#926332` at 0.8 | `#a47944` at the wall | Beaucedine Glacier, Bibiki Bay. No longer offered |
| ink | `#432206` | | Oztroja walls (Valkurm coast: `#4e2209`) |
| ink_deco | `#7e522e` | | Mount Yuhtunga outlines |
| water | `#8f8c62` at 0.5 | `#beae78` | Sea of Zafmlug, Bibiki Bay, Gugru Blue |
| water_city | `#8f8c62` at 0.5 | `#beae78` | no longer offered: the sea's colour (Spalose, 2026-12-23); Bastok Markets measured 0.35 |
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
| wave_red, wave_green, wave_blue, wave_purple | `#c2604c`, `#86c06c`, `#4672bc`, `#9a6fa8` | | the waves of the portals in Pso'Xja (Akaden, 2026-12-30), more muted than on the hand-drawn maps; the white one is `snow` |
| mesh, mesh_ground | `#dfc796`, `#a48557` | | the net of the `mesh-edge` stencils in Apollyon and what lies under it (Akaden, 2026-12-31); `mesh_ground` is close to what the hand-drawn maps have, `mesh` is by eye. Both are mixes of colours that the themes of the addon have |
| gate_locked | `#d8971a` | | between the two lines of a gate that needs a key, a lockpick or an item (R-03; Akaden, 2026-12-31) |
| grid | `#ae8259` | | Oztroja grid; `grid_shade` was taken from it |
| margin | `#541f07`, multiplied | `#4e1904` on the paper | letters and numbers of the hand-drawn sheet |
| ruler | `#b4a38f`, multiplied | `#a4814c` on the paper | dark half cells of the same sheet |
| ruler_line | `#b0888a`, multiplied | `#a26d4a` on the paper | lines of the same sheet |
| compass | `#895d2c` | | Oztroja compass |
| compass_light | `#c9a46a` | | **guess** |

Label colours come unchanged from the ornament theme ([`../ornaments/examples/theme-default.json`](../ornaments/examples/theme-default.json)) so the two files agree: label `#6e4523`, label_light `#977a54`, label_exit_field `#9c4c36`, label_residential `#5d5477`, one_way `#9c2f2a`. My own sampling lands within 18 levels of each channel (for example `#7c502a` against `#6e4523` for dark labels); the two scripts pick letter pixels differently.

The maps of some zones have a theme (`themes`), which changes every colour and not only the paper (SPEC 47). Their paper: shadowreign `#dac9a1`, abyssea `#d5a886`, dynamis `#b99e80`, escha `#ccc3af`, woe `#c6ac85`. The tints come from the margins of the hand-drawn maps. The painting behind Walk of Echoes and the soft clouds of colour in Dynamis and Abyssea are left out.

What surprised me: the maps are nearly monochrome. Snowfields, deserts and grassland all get the same ochre floor; only water, ponds, farms and gold buildings add colour; a building the game map draws as an outline stays an outline. I kept it that way and gave snow, sand and lava tokens only so the generator has somewhere to put them if Spalose wants them.

## Fills and hatching

Which fill goes where is in the style guide. The values:

- **Laid floor.** Flat `floor_built`, no glow.
- **Natural ground.** `floor_field`, darkening to `floor_edge` over the last 90 px before a natural wall, at most a quarter of a narrow way (`ground_edge`). compose works it out from the drawing; the filter `rm-ground-edge` is for the preview.
- **Sea and lakes.** Plain wash, no lines. Where the wash meets open paper (outside the map) its edge is blurred about 12 px (`rm-soft-edge`); where it meets a coast the coast line covers it. The open sea has its full colour at the coast, begins to fade about 40 px out and is gone by about 380 px (`fills.water.sea`; Spalose, 2026-12-25).
- **Ponds, farms.** Small green washes.
- **Cliffs.** `cliff-edge` ticks repeat every 32 px. The art itself marks cliffs only with the thick edge and the glow.
- **Mountains.** Single peaks and ranges use the `mountain` and `hill` stencils, which match the art (Mount Yuhtunga, Bibiki Bay, Buburimu). The hachure pattern `rm-hatch-mountain` is not used.
- **Forest.** Measured spacing of trees: 30-60 px, sizes 90-110%. `rm-hatch-forest` is not used.
- **Water lines.** `rm-hatch-water` exists for monochrome prints and is off by default.

Patterns are in px; each has a `-m` twin for the finished map (`fill="url(#rm-hatch-water-m)"`).

## Shading

The generator shades from its height maps. What the shading must show is in the style guide; these are its values. Everything here sits in the `shading` layer, multiplied (`mix-blend-mode: multiply`) over the walkable fill and clipped to the drawn floor. A value without a name and a date is a **guess** (map generator spec v2, section 10); set an opacity to 0 to turn a part off.

**Height tone**, every map. The main floor (the street most of the map stands on) keeps the plain floor colour. Floors below it are tinted toward `shading.height.low` (`#5a3a1a`) at 35% opacity, down to the scale's low end; floors above it are lightened toward `shading.height.light` (white) at up to `light_opacity` (0.6), up to its high end. In towns and dungeons the first step up already has half of that (`light_first`; Spalose, 2026-12-28). The scale runs over the map's own walkable heights, from the 5th to the 95th percentile, but over at least `min_range` (120 yalm, Beaucedine Glacier's), so a map with little height keeps nearly one colour. The same height step means the same change above and below, unless the cartographer set the scale's ends or its main floor.
- City and dungeon looks: each area between the drawn walls gets one flat tone from its median height, in 5 bands. The tone edges are the drawn walls. An area that still spans more than one band (a long ramp) is banded inside.
- World look: the light follows the height, without steps.

This replaces the earlier rule that towns are flat: the hand-drawn Lower Jeuno looks flat, the later hand-drawn maps do not.

In the open the tone only goes lighter (`shading.height.darker.field`, a proposal; that it never gets as dark as water is Spalose's, 2026-12-23), as natural ground is dark already.

**Shadow at drops**, every map (H-06, Spalose, 2026-12-23): `#e4d7c5`, multiplied, on the lower ground along the foot of a drop. That is 15% darker, three quarters of the darkest tenth of the shadows measured on the hand-drawn maps. 50% of it up to 2 yalm, 70% at 5, all of it at 20. Across, it is a band of 16 px blurred by 7.5, gone after about 32 px.

**No light on slopes** (H-03, Spalose, 2026-12-23). Stencils keep their own light from the north-west: shadow facets face south-east (rock, mountain, hut, crystal, the compass's dark halves face clockwise).

## Labels

Fonts: the art's lettering is a semibold old-style serif. The closest free faces I found are **Crimson Pro** (600 for names, 500 italic for regions, streets, doors and water) and **Uncial Antiqua** for sea names. Both are OFL and on Google Fonts. The runtime theme names Constantia; I don't know the art's real face (**guess**). The handwriting face is unknown.

The sizes and opacities of areas, buildings, regions, doors and water are Spalose's (2026-12-23); the others are the ornament theme's, measured from OCR boxes on the art:

| label | font | size |
|---|---|---|
| zone title | serif, capitals | 38 px, the height of the capitals; `assets/ornaments/title.svg` sets them in 62 px type, weight 400 |
| nation, in its banner | serif, capitals | 82 px, weight 500; the letters 1.17 times as wide |
| the line over it, such as The Kingdom of | serif | 52 px |
| exit | serif | 42 px |
| exit in a town, town side | serif | 48 px |
| area, street, square | serif italic | 36 px, 75% |
| building callout | serif | 34 px, 85% |
| region, outpost | serif italic, label | 32 px, 60% |
| door, gate | serif italic, label | 26 px, 50% |
| river, lake | serif italic, label | 28 px, 60% |
| sea, bay, strait | uncial, capitals, 1.7 times as wide, letter spacing 0.4 em, lines 64 px apart, label at 60% | 36 px |
| grid letters | serif, margin colour | 42 px, weight 500: capitals of 24 px, as on the game's maps; the letters 1.18 times as wide, as on the hand-drawn sheet |

Write capitals into the text itself. rsvg and Inkscape ignore CSS `text-transform`.

Where a label stands is in the style guide. Measured on the hand-drawn maps ([ornament survey](../ornaments/survey.md)):

- An exit's label sits about 194 px out from the exit, along its direction, with a thin arrow between. Its head is 28 px long and 20 wide, with a notch of 8 (`draw.HEAD`), three quarters of that up to 52 px from tail to tip and whole from 80 px on (`draw.head_scale`; Spalose, 2026-12-23); on the hand-drawn maps heads are 26 to 35 long and 15 to 20 wide. To the Residential Area it is about three quarters of that.
- The leader of a building's label runs level and bends once into the building.
- Labels share the ink shadow, and have a soft glow in the paper's colour where they lie mostly on plain paper (`shading.label_glow`); on a tint the paper shows round them as round symbols (`halo`; Spalose, 2026-12-23).
- Round symbols the paper shows (`halo`): a mask that takes away floor, ground and water, no glow.

## Layers

Order, bottom to top, with the ids the generator writes:

| id | owner | holds |
|---|---|---|
| `paper` | generated | the flat paper |
| `water` | both | washes, water edges, ripples, waterfalls, under the floor; faded out where it is open (no floor and no drawn line at its edge) |
| `terrain` | both | walkable fill, the darker edge of natural ground, snow, sand, lava, vegetation; the light part of the height tone |
| `shading` | generated | height tone, shadow at drops (multiply, over the fill) |
| `steps` | both | the decorator's stairs |
| `walls` | both | thick walkable edge; `walls.art` for walls you redraw |
| `buildings` | both | buildings, towers, huts |
| `decorations` | both | trees, tufts, rocks, mountains, dunes, cliff ticks |
| `labels` | both | the labels, from the map's `labels.json` |
| `ornaments` | both | the title with its levels, the compass, the nation's banner, the signs and their box |
| `grid` | generated | grid lines and the letters and numbers of the cells, multiplied over everything, labels too, so that each is a darker shade of what lies under it (Spalose, 2026-12-23) |
| `texture` | generated | the paper sheet over everything: two pictures of `assets/paper/`, linked (SPEC 47) |
| `edge` | generated | the burn along the torn edge and its rim, on every map but the towns' (SPEC 49) |

The POC's `walkable` group becomes the walkable fill inside `terrain`; its `walls` and `water` keep their names.

**Generated and hand-made stay apart.** Each layer is an Inkscape layer, `<g id="walls" inkscape:groupmode="layer">`, holding up to two sublayers:

- `<g id="walls.gen">`: the generator deletes and rewrites it on every run. Edits made here are lost.
- `<g id="walls.art">`: Spalose's. The generator copies it through unchanged and never writes into it. It sits above `.gen`.

Layers marked "generated" only have `.gen`. To change a label, the title, the compass or a sign, use the [map editor](../map-editor.md). To replace a piece of generated geometry, draw the new one in `.art`; until question 11 in the [README](README.md) is settled, hide the generated original by listing its id under `hidden` in `zones/<zone>/<id>/settings.json`. To change how every map looks, edit `tokens.json` or a stencil instead.

Map geometry takes its look from classes, so a token change restyles every map on the next build without touching the paths.

## Stencils

One file per stencil in [`../../assets/stencils/`](../../assets/stencils/), each holding a single `<symbol id="rm-<name>">`, plus `stencils.svg` with all of them, the patterns and the filters. `patterns.svg` holds the hatching patterns.

- The symbol's `viewBox` is `0 0 w h` in px at 2048: the size it is drawn at on a 2048 map.
- `rm:anchor="x y"` is the point that lands on the map position: the foot of a tree, the centre of a building, the start of a cliff segment, the centre of the compass. `tokens.json` repeats size and anchor, and `build.py` stops if they disagree.
- Colours come only from classes (`rm-f-tree`, `rm-s-detail`, `rm-c-ink`...). No colour is written in a stencil, so a palette change in the tokens reaches every stencil.
- North is up; the stencils are lit from the north-west. Bridges and cliff segments lie along x and are rotated by the generator.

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
| compass | nearly every map | | | |

The map draws no stairs, ladder or door stencil (2026-12-19); stairs are lines of the class `stair`. Their files stay here; the roles' folders leave them out, and their symbols in `stencils.svg`.

No hand-drawn map has a scale bar, so there is no stencil for one.
