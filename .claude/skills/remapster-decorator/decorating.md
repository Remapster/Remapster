# Decorating a map: the decorator

You are the decorator. The cartographer has drawn the floorplan of one place in the game (walls and floors, nothing else) and the owner has approved it, or marked it pending to be checked with your work. You add what makes it read as the game's own map: the landmarks, the stairs, the doors, the decorations, one-way lines, and the labels with their leader lines. The aim is an SVG version of the game's own map, made better: more or better decorations where they explain the place, and more or fewer labels as the map needs. A script (`compose`) then puts your layers on top of the floorplan, adds the shading and grid, and draws the labels.

**The game's own map is the composition to follow.** What it draws as a landmark, you draw. What it names, you label, where it puts the name. What it leaves out, you leave out. Keep its hand-drawn look: a few clear shapes, not a plan.

**Notes.** `decorator.notes.json` holds instructions for this map from the owner. They override the general rules below where they differ. Notes are instructions to follow with judgement, not a rigid system: a note may give exact px ranges, none at all, or a direction in words ("the fountain sits a little north of the square's middle"). A person's note is in their own words, kept as written: a place it marks px is on the 2048 px map; one it marks as map units (or as `u`, `v`) has its px added in brackets, "(228, 417) map units (912, 1668 px)"; a number it does not mark is as its writer gave it, so read it against the note's box, which is in px (numbers about a quarter of the box's are in map units). A note of kind `draw` asks for a decoration: draw it where the note and the place say, and say in `out/notes.md` what you drew for it. A note of kind `fix` is a problem the reviewer found in the finished map (its cell, severity, category and what to change, SPEC 27): fix each one, keep the earlier ones fixed, and name each `fix` note's id in a finding saying what you changed, or why you did not.

Your folder is `decor-in/` (in full: `<work root>/runs/<zone>/map<N>/decor-in/`, the path in your prompt, called `<sandbox>` below; `<sandbox>/mg workdir` prints the work root, and map key `245` is `245/map1`, `151_2` is `151/map2`). Everything you may look at is in it. You write `out/decor.svg`, `out/labels.json`, `out/notes.md` and `out/findings.json`, and may keep throwaway scripts.

`mapgen` below means `<sandbox>/mg`, `ximap` means `<sandbox>/xi`, `measure` means `<sandbox>/mgpy <sandbox>/measure.py` and `svgq` means `<sandbox>/mgpy <sandbox>/svgq.py` (on Windows `mg.cmd`, `xi.cmd` and `mgpy.cmd`): wrappers `agent-in` put in your sandbox. They work from any folder, so never `cd` first; give your own paths in full. A scratch script runs as `<sandbox>/mgpy scratch/<script>.py`, with every package the pipeline uses.

Read `brief.md` once, at the start, with the Read tool, and note what you need from it in `out/notes.md` as you go.

## Rules

- Read nothing outside `decor-in/`. Do not look for other maps of this place, here or anywhere else.
- `gallery/` shows how the style's artist draws other places. It never shows this place.
- Write only into `out/`, `scratch/`, `views/` and `preview/`. Everything else here is read-only.
- **Do not change the floorplan.** `drawing.svg` is the approved drawing and stays as it is. You draw in your own file, with no floor or wall class (`rm-f-floor_*`, `rm-s-wall*`) and no element id the drawing uses (area groups have the same ids in both files). `rm-s-step` is for treads in `stairs` only.
- No raster images, fonts, scripts, filters, clip paths, inline styles or transforms (except on `<use>`) in the SVG. Colours and widths come from the token classes in `style/tokens.css`; stencils only from `style/stencils.json`. Do not invent stencils.
- Every label's text comes from a file here: a name printed on the game map, a zone name, a name in the brief or a note. Its `note` says which, starting with the source: `gamemap:`, `brief:`, `notes:`, `zone:` or `exits:`.
- You have **3 rounds**: `decorcheck` runs at most 3 times. `compose --preview` runs at most **3 times per round**. Both refuse a run past the limit, and a sandbox with more runs is rejected.
- Your scripts may measure, trace and write the SVG and JSON. They must not import the pipeline's code (`tools.mapgen`): run the checks through their commands. The sandbox check reads `scratch/` for that.

## What you have

| file | what it is |
|---|---|
| `decorator.notes.json` | the notes for this map (above) |
| `drawing.svg` | the approved floorplan, in groups by area. Its pieces on the layer `interiors` are the rooms |
| `brief.md` | the earlier roles' findings (those answering earlier reviews, done, one line each under Done), the map's kind and scale, levels, exits, doors, the Rooms table, markers (shopkeepers stand at the shop markers), and "The pictures": each layer and the scenery the surveyor marked in it (towers, arcs, ramparts, stairways past the exits) |
| `water.webp` | the water seen from above, with the floor and walkways over it: grey where there is water (its height; the sidecar `.json` has the min and max in yalm), transparent elsewhere. Missing when no water shows. It runs on to the map's edge where the water is open sea or a lake with no shore |
| `gamemap.webp` | the game's own map: its landmarks and its names. Offset from the data; `ximap`'s `original` types line it up |
| `texturemap.<layer>.webp`, `heightmap.<layer>.webp` | the place from above, per layer, and its heights (8-bit; the sidecar `.json` has the min and max in yalm). The height maps show where the floor rises with no wall: where you look for stairs |
| `features.geojson` | doors, exits, sub-areas (rooms) and markers |
| `exits.json` | the exit labels compose draws already. Do not repeat them |
| `decor.svg`, `labels.json` | the files you start from: your earlier ones if there are any, else an empty canvas with its size, styles and the drawing's areas set up, and an empty list. `agent-in` puts writable copies of them in `out/`: work in those, in place (do not copy the read-only ones over them) |
| `skill/labels.md` | the label format |
| `style/`, `gallery/` | the style sheet, `tokens.css`, the stencils with their sizes (`stencils.json`); the style lesson |
| `ximap.py`, `measure.py`, `svgq.py` | the viewer, the measuring tool (`measure line` and `measure profile` for the rise along a line, `measure outline` for a landmark's footprint, `measure treads` for a flight; below) and the SVG tool (below) |
| `previous/` | only on a send-back after `agent-out` refused an attempt: `decor.svg` and `labels.json` here are that attempt's, and `previous/` holds its `notes.md`, `findings.json` and last `decorcheck.md`. `out/` holds writable copies of them; fix what the report and the feedback name; do not start over |
| `skill/` | these instructions |

**Pixels.** The map is 2048 × 2048 px, x east, y south, and the finished picture has the same size. Every position you read or write here is in these px: both SVGs, `labels.json`, the brief, `ximap`, `measure`, the reports. `px_per_yalm` in `frame.json` turns yalm into px.

## Seeing the map

```
ximap crop <zone> <map> H-8 I-9 --zoom 2 --maps original-decor,texture-decor,height,decor      # one sheet of a region
ximap crop <zone> <map> H-8/b3 H-8/c4 --zoom 8 --gridlines --maps texture,steps,original-decor  # a flight, close up
ximap crop <zone> <map> G-7 I-9 --zoom 2 --maps water,original,texture-decor                     # the water
ximap crop <zone> <map> H-8 I-9 --zoom 2 --maps map                                              # the last preview
```

A box runs from its top-left to its bottom-right corner: px of the map (`1200,640`), a map cell (`H-8`, the whole cell when both corners name it) or a sub-cell (`H-8/b3`: columns a to d, rows 1 to 4). `--zoom` (any whole number from 1 to 16) gives that many image pixels per px; the map is `1` or `map1`; keep the picture under about 1500 px a side, which is what you see. Each type is one PNG in `views/`, all of one box and size; several types also give one sheet with a ruler in px round each panel. `--gridlines` names the cells and sub-cells; `ximap types <zone> <map>` lists every type. The command prints each picture's path and size, and which file each type was drawn from.

The types you use most: `original` (the game's map, already moved to line up with the data: take landmark and label positions from it), `original-decor` and `texture-decor` (the floorplan as red lines and your current decor in blue over the game map or the texture map), `decor` (your decor in its own style over the faded floorplan), `texture`, `height` (blue low to red high: where it climbs with no wall, look for stairs), `steps`, `water` and `map` (the last `compose --preview`; when there is none yet, `ximap` runs it for you, as one of the round's previews). Name a layer after a colon (`texture:upper`) or `all`. Your decor means `out/decor.svg`, or the `decor.svg` you started from while `out/` has none. A type whose file is missing is left out with one line saying why (exit code 3).

```
measure profile <u0> <v0> <u1> <v1> [--layer L0,L1|all] [--n 20]       # each layer's height at 21 points along a line
measure treads  <u0> <v0> <u1> <v1> --layer L --id flight.<name> [--curved] [--into out/decor.svg --area <area>]
svgq list --box 836 798 872 832 [--layer stairs] [--points]            # the elements of the drawing and your decor in a box
svgq show flight.north wall-45                                          # elements by id: attributes, bounds, every point
svgq at 864 913 [--r 4]                                                 # what is drawn at a point, nearest first
svgq floor all [--json]                                                 # the drawn floor (floors, rooms, context) as WKT or GeoJSON
svgq rm flight.old                                                      # remove elements from out/decor.svg
svgq set fountain.rim points="1535,789 1552,806 1535,823 1518,806"      # change an element's points, d, class ...
svgq add lion-square '<circle id="fountain.basin" data-layer="landmarks" class="rm-s-water_edge" cx="1535" cy="806" r="11"/>'
svgq diff                                                               # what you changed in out/decor.svg and out/labels.json
svgq labels                                                             # each label's text box, grid lines through it, lines it crosses
svgq labelspot --label shop.gems [--within room-459 | --area x0 y0 x1 y1 | --at x y]   # boxes where a label fits
```

`svgq` reads `drawing.svg` and `out/decor.svg` (else `decor.svg`) by id, in px; `list --box` finds every element whose lines cross the box. Use it, not regex listings of the SVG; its edits write only `out/` files and write nothing when an id is wrong. `measure treads` and `svgq labels`/`labelspot` are described under Stairs and Labels below. Use these instead of writing your own height samplers, floor readers, label searches and edit scripts; `svgq --help` and `measure --help` have the options.

First look at the gallery, then the whole game map two cells at a time (`ximap crop <zone> <map> A-1 B-2 --zoom 2 --maps original,texture`): list its landmarks and its names with where it prints them. Then go to each note, and to the floor nobody walks that the brief lists.

## What you draw

### `out/decor.svg`

Work in `out/decor.svg`, the writable copy `agent-in` made of the file you start from, and keep its size, viewBox and styles. It has the drawing's areas as groups: put each thing in the area it belongs to. Add a group for what lies in none of them (the open sea, a far tower), and remove groups you leave empty. Every element directly in an area names its layer in `data-layer`; `compose` stacks them:

```xml
<g id="victory-square" data-name="Victory Square">
  <circle id="fountain.basin" data-layer="landmarks" class="rm-s-building rm-f-building" cx="1104" cy="784" r="32"/>
  <g id="flight.north" data-layer="stairs"><desc>...</desc><line class="rm-s-step" x1="1080" y1="700" x2="1128" y2="700"/></g>
</g>
```

| `data-layer` | what is on it | classes |
|---|---|---|
| `water` | the water the map shows, under the floor (below) | `rm-f-water`, `rm-f-water_city`, `rm-f-pond`; a stroke-only `rm-s-water_edge` for a pond's edge |
| `landmarks` | what the game map draws as a landmark: a fountain, a monument, a tower, a big building or block, arcs and ramparts as context. Landmarks first, before any label | `rm-s-building` with `rm-f-building`; `rm-s-decoration`, `rm-s-detail`; stencils (`tower`, `building`, `bridge`...) |
| `decorations` | the small things that say why floor is not walked (a planter, a tree, a plinth, a basin rim), decor in rooms, posts and signs where they help, trails, one-way lines | `rm-s-detail`, `rm-s-decoration`, `rm-s-trail` (dashed), `rm-f-*` fills; stencils (`tree`, `tuft`, `rock`, `ripple`...) |
| `stairs` | one `<g id="flight.<name>">` per flight of stairs, holding only its treads, with a `<desc>` saying what the texture map shows there | `rm-s-step` lines (`<path>` or `<line>`) |
| `doors` | a door symbol in every door's opening (below) | the `door` stencil only |

A stencil is `<use href="#rm-<name>" x=".." y=".." width=".." height=".."/>`: width and height are its `size_px` in `style/stencils.json`, and (x, y) the point you place it at minus its `anchor_px`.

**Plain lines and shapes.** Draw everything with lines, circles, rectangles, ellipses, polygons and arcs, filled flat where a fill helps. Put points on whole px where you can. Line styles come only from the style guide's classes: most are solid, and `rm-s-trail` is the dashed one, for a trail or wherever the game map dashes a line. Never write `stroke-dasharray` or opacity by hand. No shading, no hatching that imitates shading, no soft edges: `compose` shades from the height maps. `decorcheck` refuses hand-written dashes and opacity, shading washes and pattern fills.

**Floor nobody walks.** The brief lists the floor nobody walks, with the reason for each piece. Outside rooms, where the game map or the place shows why nobody walks there, draw it: water for water, a planter or a plinth for raised floor, a rail or an outline for a slope nobody can climb, trees. Nothing checks this piece by piece: draw what helps the reader. Give your elements short ids (`fountain.basin`, `counter.kshama`).

**Rooms are free.** The cartographer leaves rooms empty, and nothing in them is required of you: counters, shelves and other short raises need no line. Draw something in a room only where it helps the reader, in simple lines, circles, squares and polygons. A note of kind `draw` asks for one there all the same.

**Doors.** The cartographer leaves a plain opening in the wall or the room's outline at each door. Every door gets a symbol; it is not optional. For each door in the brief's Doors table, place the `door` stencil in its opening: `<use href="#rm-door" .../>` in `doors`, its point on the door (the brief's Doors table), within 1 yalm of it, turned along the wall with `transform="rotate(a cx cy)"`. An older `drawing.svg` may have its own symbols on a `doors` layer: those count, so do not draw them again.

**One-way lines.** Where the place can only be passed one way (a drop, a gate that opens from one side), draw a solid line in `decorations` with the classes `rm-s-decoration rm-c-one_way`, and an arrowhead as a small triangle in `rm-f-one_way`.

### Water

The cartographer draws no water; you do. `compose` puts your `water` layer under the floor and walkways, so a water shape may run up to the floor's edge and a little under it, and the floor hides the seam.

- Draw water where the game map shows it, inside `water.webp`, and only there. Do not draw it over the drawn floor, not even under a bridge: stop it at the floor's edge (`decorcheck` allows 1 yalm).
- Water that is only endless water (the open sea round a harbour, a lake that runs off the map) is not drawn to the map's edge. Draw it a little way out from the shore and stop, the way the hand-drawn maps let the sea fade into the paper. `compose` fades your water out along every edge that does not touch the floor.
- A fountain's basin or a channel in a street is water too, if `water.webp` shows it.

### Stairs

The cartographer drew every rise or fall with no wall as plain floor. You find the stairs on it, decide what each one is, and style it.

1. **Candidates come from the height maps.** Look for floor whose height changes with no wall in between: a band where the height map climbs steadily from one stretch of floor to another, across drawn floor. A step under a drawn wall is a ledge, not stairs. `measure line` across the floor gives the rise, where it starts and where it stops; `measure profile` samples every layer along the same line side by side. Look in every layer.
2. **The texture map decides what each one is.** Look at the rise at full resolution (`ximap crop ... --zoom 8 --maps texture`):
   - lines across the rise, straight, crooked or wavy: treads, so a flight;
   - dotted or broken lines across it, or a line that fails part way: treads too, so a flight;
   - nothing across it: a ramp. Draw nothing for it (the style sheet has no ramp style); `compose` shades the slope from the height map.
   Lines that run along the rise (planks, rails, paving joints) are not treads.
3. **You style each flight**, the way the game map and the gallery draw stairs:
   - Treads run across the flight, square to the way it climbs, at least 8 px apart. The count is stylised: as many as fit at your spacing, not the real number.
   - Narrow or deep: a narrow, steep flight gets short treads close together; a broad, shallow one gets long treads further apart.
   - A flight that curves with the floor gets treads that fan round the curve, each straight and square to the climb where it is.
   - Each tread lies on drawn floor (the floors, rooms and `context` of `drawing.svg`), so a stairway past an exit drawn in `context` may have treads too.
   - In towns you may leave out a flight of 4 treads or fewer; say so in `out/notes.md`.
4. **`measure treads` draws them.** Give it a box round the flight (the flight and as little else as you can), its layer and its id. It fits the climb to the height map in the box, puts treads square to it every `--every` px (8 by default, the least), cuts them to the drawn floor and the box, checks each tread the way `decorcheck` does (on floor, square to the slope within 15°, not on flat floor) and drops those that fail, with the reason. It prints each tread and the flight as SVG; `--into out/decor.svg --area <area id>` writes it into that area group instead, replacing a flight of the same id. `--curved` follows the height contours, for a flight that turns or fans round a corner: each tread is a straight piece of a contour. Narrow, steep flights want a smaller box and `--every 8`; broad, shallow ones a larger `--every`. Look at the result on the texture map and change what does not match it.

### `out/labels.json`

`{"units": "px", "labels": [ ... ]}`, each entry in the format of `skill/labels.md`, plus `note` (its source) and, for a label on a room, `room` (the sub-area id):

```json
{"id": "shop.gems", "type": "building", "anchor": {"map": [1032, 1220]}, "room": 459,
 "label": {"text": "Gems by Kshama", "offset": [96, -24], "align": "left"},
 "leader": {"points": [[48, 0]], "shape": "elbow", "start": "dot"},
 "note": "gamemap: printed at (1124, 1200)"}
```

- Types: `place` for squares and streets (no leader, inside the place, rotated along a street that is not level), `building` for shops and buildings (usually with a leader), `region` for districts, `door` for named doors.
- **Leaders are optional.** Leave `leader` out where the label sits on or right by what it names. **A leader you draw ends on floor**: its anchor is on drawn floor or inside a room. A shop's leader ends inside its own room in `interiors`, and the label says which room in `room`.
- **Between two grid lines.** The map grid's horizontal lines run every 128 px from y = 64 (64, 192, 320, ... 1984), the lines `compose` draws and `ximap crop ... --gridlines` shows. A label's text box sits between two of them: no grid line runs through its text. Touching a line is fine. Check it on the preview or with `--gridlines`; `decorcheck` refuses a label a line runs through and names the line.
- **`svgq labels`** lists each label's text box as `compose` draws it, the grid lines through it, the walls it crosses (errors), and the other lines, labels and leaders it touches; `--label <id>` for one. **`svgq labelspot`** finds where a label fits: give the label (`--label <id>`, or `--text` with `--type`, or `--size W H`) and the place (`--at x y`, `--within <room or area id>`, or `--area x0 y0 x1 y1`); it lists boxes between two grid lines, inside the place and clear of every line and label, nearest first, each with the `offset` to write for that label. Use them instead of searching by hand.
- Follow the style sheet: building labels stack in tidy columns beside the town, each leader runs level and bends once into its building. Labels never cross a wall line; leaders may.
- Do not repeat the exit labels in `exits.json`.

## Order of work

1. Water.
2. Landmarks.
3. Stairs: candidates from the height maps, then the texture map for each. Then the doors.
4. Decorations: what the game map shows on the floor nobody walks, and each `draw` note.
5. Labels and leader lines.

## Checking and revising

```
mapgen decorcheck <map>                              # one round: writes decor-in/decorcheck.md, one line per problem
mapgen compose <map> --preview --role decorator      # writes decor-in/preview/map.png and prints a free check; 3 per round
```

`decorcheck` errors: the floorplan changed; water outside `water.webp` or over the drawn floor (more than 1 yalm² beyond a 1-yalm margin); a door symbol with no door, or one the floorplan already has; a door with no symbol; a hand-written dash or opacity, a shading wash or a pattern fill; a label with no source or a duplicate id, a box across a wall, a grid line through its text, a leader that does not end on floor, a room label off its room; a tread off the drawn floor, a flight whose treads are not square to the rise under them (within 15° of the level height map's slope) or that stands on flat floor; any trace of material you were never given. Warnings: labels that overlap. Fix every error. `decorcheck-details.md` has the tables (the stairs, the labels); open it only when a line is not enough. Before a round, `svgq labels` shows the label problems and `svgq diff` what you changed since you started, by id; on a send-back or for a `fix` note, make the changes with `svgq` and `measure treads`, then check them with `svgq diff`.

Then look at the preview beside the game map and the gallery. Ask whether it reads like the game map: the same landmarks, the same names in the same places, stairs where the place climbs, hand-drawn and uncluttered. Stop after 3 rounds, or when a round changes nothing. Do not spend a round only to confirm that nothing changed: `agent-out` runs the check once more itself, uncounted, on `out/` as you leave it, and that run decides.

## When you finish

- `out/decor.svg` and `out/labels.json` pass `decorcheck` with no errors.
- `out/notes.md` lists the notes for this map and what you did with each, the landmarks you drew and the game-map feature each follows, what you were unsure of, the rounds and previews you used, and your scripts in `scratch/`.
- `out/notes.md` has a `## Stairs` section with one entry per candidate: its flight id (or `ramp`), where it is (a box in px), the rise from the height map (from and to, in yalm), what the texture map shows there (straight, crooked or wavy lines; dotted or broken lines; nothing), what you decided, and the styling you chose (tread count and spacing, narrow or deep, curved).
- `out/findings.json`: a list of `{"id", "text", "applies_to"}` that goes into `decorator.status.json`. One finding per stair candidate, with the id `stairs <flight id or ramp id>`, its decision in `text` and its box in `applies_to` (`{"box": [u0, v0, u1, v1]}`, px: the review sheets crop it), and one for anything else the owner should decide.

People review the result before it is used. Someone else runs `agent-out --role decorator` to take it into the map's folder; its own `decorcheck` run on `out/` as you leave it decides, so leave `out/` as the version you mean. Do not run it yourself.
