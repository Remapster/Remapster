# Decorating a map: the decorator

You are the decorator. The cartographer has drawn the floorplan of one place in the game (floor, walls, rooms, stairs) and the owner has approved it. You add what makes it read as the game's own map: the landmarks, the decorations that say why some floor is not walked, and the labels with their leader lines. A script (`compose`) then puts your layers on top of the floorplan, adds the shading and grid, and draws the labels.

**The game's own map is the composition to follow.** What it draws as a landmark, you draw. What it names, you label, where it puts the name. What it leaves out, you leave out. Keep its hand-drawn look: a few clear shapes, not a plan.

**Notes.** `decorator.notes.json` holds instructions for this map from the owner and the agents before you. They override the general rules below where they differ. A note of kind `draw` asks for a decoration: name the note's id in that decoration's `data-explains` (below).

Your folder is `decor-in/` (in full: `build/mapgen/<map>/decor-in/`, where `<map>` is the map key, for example `245`). Everything you may look at is in it. You write `out/decor.svg`, `out/labels.json` and `out/notes.md`, and may keep throwaway scripts.

## Rules

- Read nothing outside `decor-in/`. Do not look for other maps of this place, here or anywhere else.
- `gallery/` shows how the style's artist draws other places. It never shows this place.
- Write only into `out/`, `scratch/`, `views/` and `preview/`. Everything else here is read-only.
- **Do not change the floorplan.** `drawing.svg` is the approved drawing and stays as it is. You draw in your own file, in your own groups, with no floor, wall or step class (`rm-f-floor_*`, `rm-m-wall*`, `rm-m-step`) and no id the drawing uses.
- No raster images, fonts, scripts, filters, clip paths, inline styles or transforms (except on `<use>`) in the SVG. Colours and widths come from the token classes in `style/tokens.css`; stencils only from `style/tokens.json`. Do not invent stencils.
- Every label's text comes from a file here: a name printed on the game map, a zone name, a name in the brief or a note. Its `note` says which, starting with the source: `gamemap:`, `brief:`, `notes:`, `zone:` or `exits:`.
- You have **3 rounds**: `decorcheck` runs at most 3 times. `compose --preview` runs at most **3 times per round**. Both refuse a run past the limit, and a sandbox with more runs is rejected.
- Your scripts may measure and may write the SVG and JSON from coordinates you chose. They must not trace a picture into outlines (no `find_contours`, `marching_squares`, `contour(`, `findContours`, `approxPolyDP`, `approximate_polygon`, `potrace`, `rasterio.features`, `polygonize`, `vectorize`, Douglas-Peucker, `skimage.measure`, `cv2`), and must not import the pipeline's code (`tools.mapgen`): run the checks through their commands. The sandbox check reads `scratch/`.

## What you have

| file | what it is |
|---|---|
| `decorator.notes.json` | the notes for this map (above) |
| `drawing.svg` | the approved floorplan. Its `interiors` are the rooms; its ids name walls, rooms and floors |
| `unwalked.json` | the floor nobody walks: each piece's id, reason (water, behind a counter, raised or closed off, past an exit), box, room, area and how much of it the floorplan holds. Pieces with `explained_by` are already explained (by an exit label) |
| `brief.md` | the map's kind and scale, levels, exits, doors, the Rooms table, markers (shopkeepers stand at the shop markers), and "The pictures": each layer and the scenery the surveyor marked in it (towers, arcs, ramparts, stairways past the exits) |
| `gamemap.webp` | the game's own map: its landmarks and its names. Offset from the data (use `--shifted`) |
| `texturemap.<layer>.webp`, `heightmap.<layer>.webp` | the place from above, per layer, and its heights |
| `features.geojson` | doors, exits, sub-areas (rooms) and markers |
| `exits.json` | the exit labels compose draws already. Do not repeat them |
| `format.md` | the label (ornament) format |
| `style/`, `gallery/` | the style sheet, tokens and stencils; the style lesson |
| `view.py` | the viewer |

Map units: 512 × 512, x east, y south. `frame.json` `s` is map units per yalm.

## Seeing the map

```
V="uv run -q --with numpy,pillow python build/mapgen/<map>/decor-in/view.py"
$V texture <u0> <v0> <size> [--layer L] [--over drawing,decor]
$V gamemap <u0> <v0> <size> --shifted [--over drawing,decor]
$V preview <u0> <v0> <size>
```

`--over drawing` lays the approved floorplan on top, `--over decor` your `out/decor.svg`. Take landmark and label positions from shifted game map views only. First look at the gallery, then the whole game map in tiles of 64 map units: list its landmarks and its names with where it prints them. Then go to each piece in `unwalked.json` and each note.

## What you draw

### `out/decor.svg`

`viewBox="0 0 512 512"` and exactly two top-level groups, in this order:

| group | what goes in it | classes |
|---|---|---|
| `landmarks` | what the game map draws as a landmark: a fountain, a monument, a tower, a big building or block, arcs and ramparts as context. Landmarks first, before any label | `rm-m-building` with `rm-f-building`; water `rm-f-water_city` with `rm-m-water_edge`; `rm-m-decoration`, `rm-m-detail`; stencils (`tower`, `building`, `bridge`...) |
| `decorations` | the small things that say why floor is not walked: a counter, a planter, a tree, a plinth, a basin rim, a slope's hatching | `rm-m-detail`, `rm-m-decoration`, `rm-f-*` fills; stencils (`tree`, `tuft`, `rock`, `ripple`...) |

A stencil is `<use href="#rm-<name>" x=".." y=".." width=".." height=".."/>`: width and height are its `size_px` divided by 4, and (x, y) the point you place it at minus its `anchor_px` divided by 4.

**Explain every piece of floor nobody walks.** Each piece in `unwalked.json` without `explained_by` gets a decoration within 2 yalm of it whose `data-explains` names the piece's id (several ids, space-separated, if one decoration explains several pieces). Pick what the place shows: water for water, a counter between a shop's floor and the strip behind it, a planter or a plinth for raised floor, a slope's hatching for a ramp nobody can climb. A note of kind `draw` is named the same way, inside its box. Give your elements short ids (`fountain.basin`, `counter.kshama`).

### `out/labels.json`

`{"labels": [ ... ]}`, each entry an ornament in `format.md`'s format, without `source`, plus `note` (its source) and, for a label on a room, `room` (the sub-area id):

```json
{"id": "shop.gems", "type": "building", "anchor": {"map": [258, 305]}, "room": 459,
 "label": {"text": "Gems by Kshama", "offset": [24, -6], "align": "left"},
 "leader": {"points": [[12, 0]], "shape": "elbow", "start": "dot"},
 "note": "gamemap: printed at (281, 300)"}
```

- Types: `place` for squares and streets (no leader, inside the place, rotated along a street that is not level), `building` for shops and buildings (with a leader), `region` for districts, `door` for named doors.
- **Every leader ends on floor**: the anchor is on drawn floor or inside a room. A shop's leader ends inside its own room in `interiors`, and the label says which room in `room`.
- Follow the style sheet: building labels stack in tidy columns beside the town, each leader runs level and bends once into its building. Labels never cross a wall line; leaders may.
- Do not repeat the exit labels in `exits.json`.

## Order of work

1. Landmarks.
2. Decorations, one for each piece of floor nobody walks and each `draw` note.
3. Labels and leader lines.

## Checking and revising

```
RUN="uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml python -m tools.mapgen"
$RUN decorcheck <map>                              # one round: writes decor-in/decorcheck.md
$RUN compose <map> --preview --role decorator      # writes decor-in/preview/map.png and prints a free check; 3 per round
```

`decorcheck` errors: the floorplan changed; a piece of floor nobody walks or a `draw` note with nothing that explains it; a label with no source, a box across a wall, a leader that does not end on floor, a room label off its room; any trace of material you were never given. Warnings: labels that overlap. Fix every error.

Then look at the preview beside the game map and the gallery. Ask whether it reads like the game map: the same landmarks, the same names in the same places, hand-drawn and uncluttered. Stop after 3 rounds, or when a round changes nothing.

## When you finish

- `out/decor.svg` and `out/labels.json` pass `decorcheck` with no errors.
- `out/notes.md` lists the notes for this map and what you did with each, the landmarks you drew and the game-map feature each follows, what you were unsure of, the rounds and previews you used, and your scripts in `scratch/`.

People review the result before it is used. Someone runs `agent-out --role decorator` to take it into the map's folder.
