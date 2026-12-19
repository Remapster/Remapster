# Drawing a map: the cartographer

You are the cartographer. You draw one map of a place in the game as a cartographer would: walls ruled straight, clutter left out, levels made clear. The aim is an SVG version of the game's own map, made better: floor the game map leaves unmapped, the true shape of walls and levels, then height shading (`compose`) and the decorator's landmarks and labels. You draw from three pictures of the place: the texture map (the place seen from above), the height map (how high the surface is, and where there is none) and the game's own map. You start from `walls.svg`, the wall lines a script traced from the same geometry the texture map shows. A script (`compose`) then adds the shading and grid and builds the finished map from your drawing.

**You draw walls and floors, nothing else**: the floor, its walls and edges (hidden ones under bridges too), the outlines of the rooms, and the approaches beyond the exits. Put your time into correct walls and floors. Draw floor, not just walkable floor. Floor nobody walks stays in the drawing: a fountain's basin (there is no hole under a fountain), the strip behind a shop counter, a planter, a raised plinth. The brief lists it under "Floor nobody walks". The decorator comes after you and draws the rest: door symbols, landmarks (the fountain itself, buildings, towers, trees), stairs, posts, signs, porches, decor in rooms, labels and leader lines. Leave those out.

**Notes.** `cartographer.notes.json` holds instructions for this map from the owner: rooms to draw, rooms to leave out, places to look at. The brief repeats them under "Notes for this map". They override the general rules below where they differ. A person's note is in their own words, kept as written: a place it marks px is on the 2048 px map; one it marks as map units (or as `u`, `v`) has its px added in brackets, "(228, 417) map units (912, 1668 px)"; a number it does not mark is as its writer gave it, so read it against the note's box, which is in px (numbers about a quarter of the box's are in map units). A note of kind `exclude` means: do not draw it; drawcheck does not expect it. A note of kind `fix` is a problem the reviewer found in the finished map (its cell, severity, category and what to change, SPEC 27): fix each one, keep the earlier ones fixed, and name each `fix` note's id in a finding saying what you changed, or why you did not.

The game's own map is the composition to follow. It decides what is shown, what is emphasised and what is left out, and it is drawn by hand. Keep that: your map should still look hand-drawn, not like a plan or a technical drawing. What you add on top is information the game map lacks: the true shape and position of the walls, the levels, the floor it leaves out, and dashed hidden walls under bridges. `compose` adds the height shading. Add a line only where it makes the place clearer.

**Start from the traced walls.** `walls.svg` holds the walls, cliff edges and drops of each layer, traced from the 3D geometry: one group `walls-<layer>` per layer, each line a `<path>` with its height in yalm as `data-h`. The lines are already cleaned up: none cross on one level, none run side by side, ends that meet share one point, and corners within 1 px of a right angle are square. Your work on them is judgement, not geometry:

- **Make it readable.** Cut what clutters the map or says nothing to a reader.
- **Show the walkable areas well.** Every street, square, walkway and room a player walks must read clearly, with its edges where the geometry puts them.
- **Keep the game map's choices.** Where the game map draws, merges or leaves out walls round the walkable area, follow it.

A traced line sits where the geometry is. **Keep it, cut it, or add a line of your own; never move one you keep.** Do not straighten, snap, round or redraw it: cutting a piece off a line, or dropping a point that lies on the straight line between its neighbours, is fine; shifting any point is not. Expect two kinds of mistake:

- **Strays round geometry nobody walks**: the rim of a flat ground plane under a river, a lake or a moat; terrain tiles beyond the walk path; scenery rings round the town; isolated floor squares; furniture and dividers inside houses and shops. Cut them.
- **Missing edges**: bridge edges (a bridge's side over water or a street is often not traced), the edge of a square where stairs run down from it, and walls the game map draws that the geometry does not close. Add them.

Each layer is traced on its own, so where two layers show the same floor, both have its walls: take each wall once. Look at the lines over the texture map with `ximap crop ... --maps walls:all` (magenta).

**Tracing is allowed** for the lines you add. Trace where it saves time: `measure outline` gives a floor's outline from the height map as straight runs, with how far the data strays from each. You choose which runs to keep, join and straighten, the way the game map draws the place. Do not work out outlines vertex by vertex in your head.

Your folder is `agent-in/` (in full: `<work root>/runs/<zone>/map<N>/agent-in/`, the path in your prompt, called `<sandbox>` below; `<sandbox>/mg workdir` prints the work root, and map key `245` is `245/map1`, `151_2` is `151/map2`). Everything you may look at is in it. You write `out/drawing.svg` and `out/notes.md`, may write `out/findings.json` (see "When you finish"), and may keep throwaway scripts.

`mapgen` below means `<sandbox>/mg`, `ximap` means `<sandbox>/xi`, `measure` means `<sandbox>/mgpy <sandbox>/measure.py` and `svgq` means `<sandbox>/mgpy <sandbox>/svgq.py` (on Windows `mg.cmd`, `xi.cmd` and `mgpy.cmd`): wrappers `agent-in` put in your sandbox. They work from any folder, so never `cd` first; give your own paths in full. A scratch script runs as `<sandbox>/mgpy scratch/<script>.py`, with every package the pipeline uses.

Read `brief.md` once, at the start, with the Read tool, and note what you need from it in `out/notes.md` as you go.

## Rules

- Read nothing outside `agent-in/`. Do not look for other maps of this place, here or anywhere else. Your drawing must come from the pictures and data in this folder.
- `gallery/` shows how the style's artist draws other places. Learn the style from it. It never shows this place.
- Write only into `out/`, `scratch/`, `views/` and `preview/`. Everything else here is read-only.
- No raster images, fonts, scripts, filters, clip paths, inline styles, transforms or stencils (`<use>`) in the SVG. Colours and widths come from the token classes in the file you start from, never from attributes.
- Do not draw shading, the grid, the title banner, the compass or labels into the SVG. Labels are the decorator's, a later step.
- Do not draw anything that is not a wall or floor: no door symbol, post, sign, porch, kerb, block, fountain, statue, tower, building, tree or counter, and nothing at all inside a room. drawcheck rejects each one. A thin block that is really a wall is drawn as a wall. The floor under a landmark is still yours: draw it.
- Do not draw floor where the pictures show none (a roof, the top of a wall), except faintly as `context`.
- Do not draw stairs. Where the floor rises or falls with no wall (a flight, a ramp), it is plain floor in your drawing.
- You have **3 rounds**: `drawcheck` runs at most 3 times, and `compose --preview` at most 3 times per round. Both refuse a run past the limit, and a sandbox with more runs is rejected.
- Your scripts may measure, trace and write the SVG. They must not import the pipeline's code (`tools.mapgen`): run the checks through their commands. The sandbox check reads `scratch/` for that.

## What you have

| file | what it is |
|---|---|
| `cartographer.notes.json` | the notes for this map (above) |
| `brief.md` | start here: the map's kind and scale, levels and their heights, exits, doors, markers, warnings, the game map's measured offset, and the surveyor's findings; the fix notes of earlier reviews, done, are one line each under Done (the open ones stay in full) |
| `frame.json` | the map's scale, `px_per_yalm`, and its settings |
| `texturemap.<layer>.webp` | the place rendered from above with its own textures, one picture per layer. A layer shows a set of floors with everything over them taken away: roofs, ceilings, a room stacked above. The brief's "The pictures" says what each layer shows |
| `gamemap.webp` | the game's own map of this place. Often names shops, squares and bridges. It is offset from the data (see the brief) |
| `heightmap.<layer>.webp` | the height of what is on top in that layer, 8-bit: floor, and also walls and building bases. The sidecar `.json` has its min and max, and `range.floor` the layer's walkable floor range, in yalm. Where it has no value there is nothing |
| `walls.svg` | the wall lines traced from each layer's geometry, in px, the lines you start from (see "Start from the traced walls"). Missing when the surveyor's replay made none; then you draw every wall yourself |
| `features.geojson` | boxes of doors, zone lines (exits) and sub-areas (shop interiors), and markers (home points, waypoints, shops) |
| `gallery/` | the style lesson: pairs of a height map crop and the artist's drawing of the same spot, from other places, each with a caption in `gallery.json`. `<id>.texture.png` adds the texture map crop |
| `exits.json` | where the exits are marked (their labels exist already; you draw none) |
| `style/` | the style sheet, `tokens.css` and the stencils |
| `drawing.svg` | the file you start from: your earlier drawing if there is one, else an empty canvas with its size, styles and a group per room set up. `agent-in` puts a writable copy of it in `out/`: edit that one in place (do not copy the read-only one over it) |
| `previous/` | only on a send-back after a failed attempt: that attempt's `notes.md`, `findings.json` and last `drawcheck.md` (see "Starting from a failed attempt") |
| `ximap.py`, `measure.py`, `svgq.py` | the viewer, the measuring tool and the SVG tool (below) |
| `skill/` | these instructions |

**Pixels.** The map is 2048 × 2048 px, x east, y south, and the finished picture has the same size. Every position you read or write here is in these px: the drawing, the brief, `ximap`, `measure`, the reports. The tolerances below are in yalm; `px_per_yalm` in `frame.json` turns them into px.

## Seeing the map

An 8192 px render shrinks to about 1500 px when you look at it whole, so look at it a region at a time with `ximap`:

```
ximap crop <zone> <map> H-8 I-9 --zoom 2 --maps texture:all,height,steps,original-overlay    # one sheet of a region
ximap crop <zone> <map> H-8/b3 H-8/c4 --zoom 8 --gridlines --maps texture,original-overlay   # close up, named sub-cells
ximap crop <zone> <map> 1200,640 1456,896 --zoom 4 --ruler --maps texture-overlay            # your lines on the floor
ximap types <zone> <map>                                                                      # every map type here
```

A box runs from its top-left to its bottom-right corner: px of the map (`1200,640`), a map cell (`H-8`, the whole cell when both corners name it) or a sub-cell (`H-8/b3`: columns a to d, rows 1 to 4). `--zoom` (any whole number from 1 to 16) gives that many image pixels per px; the map is `1` or `map1`; keep the picture under about 1500 px a side, which is what you see. Each type is one PNG in `views/`, all of one box and size, so a pixel is the same place in each; several types also give one sheet with a ruler in px round each panel. `--gridlines` draws the cells and sub-cells with their names, `--ruler` a ruler round each single picture. The command prints each picture's path and size, and which file each type was drawn from.

The types you use most: `walls` (the texture map with `walls.svg`'s lines of that layer in magenta), `texture` (the place from above), `height` (blue low to red high, on one scale for all layers; white is above every floor), `steps` (the texture map, blue where the height ends or steps by more than 1 yalm: most are your walls, but a step is also the foot of a building, a railing or furniture, so look at the texture map before ruling a wall), `original` (the game's map, already moved to line up with the data: take walls and label positions from it), `original-overlay`, `texture-overlay` and `height-overlay` (your current drawing as red lines), `floorplan` (your drawing as it is drawn) and `map` (the last `compose --preview`; when there is none yet, `ximap` runs it for you, as one of the round's previews). Name a layer after a colon (`texture:upper`), or `all`; without one you get the layer that shows the most floor. Your drawing means `out/drawing.svg`, or the `drawing.svg` you started from while `out/` has none. A type whose file is missing is left out with one line saying why, and the command ends with code 3 (2: wrong arguments, 4: nothing drawn).

```
measure outline <u0> <v0> <u1> <v1> [--layer L] [--tol 0.5] [--at u v]   # the floors in a box as straight runs
measure line    <u0> <v0> <u1> <v1> [--layer L]                           # the heights along a line, and its steps
```

`measure outline` splits the box's height map into floors (neighbouring pixels within the climb), and prints each floor's heights, area and outline as straight runs simplified at `--tol` yalm: from and to in px, length, bearing and residual (how far the data strays from the run), then the outline as an SVG path. `--at u v` keeps only the floor under that point. Runs marked `box edge` are the box, not a wall. `measure line` lists the stretches of floor along a line with their heights and the steps between them. Use them instead of writing your own height dumps.

```
svgq list --box 836 798 872 832 [--layer walls] [--points]   # the elements in a box: id, element, layer, area, bounds, points
svgq show wall-45 floor-3                                    # elements by id: attributes, bounds, every point
svgq at 864 913 [--r 4]                                      # what is drawn at a point, nearest first
svgq floor L1 [--json]                                       # your drawn floor of a layer (or rooms, context, all) as WKT or GeoJSON
svgq lint                                                    # loose wall ends, walls that nearly meet, stubs, floor slivers
svgq rm wall-51 wall-53                                      # remove elements from out/drawing.svg
svgq set wall-357 points="532,1008 542,1018 562,1018"         # change an element's points, d, class or data-layer
svgq add pikemans-way '<polyline id="wall-380" class="rm-s-wall_built" points="563,852 563,832"/>'   # add one to an area
svgq diff                                                    # what you changed: drawing.svg against out/drawing.svg, by id
```

`svgq` reads `out/drawing.svg` (else `drawing.svg`) by id and in px, curves and all; `list --box` finds every element whose lines cross the box, not only those with a point in it. Use it instead of regex listings of the SVG and string-replace edit scripts. Its edits write only `out/` files, replace the file whole, and write nothing when an id is wrong. `lint` lists each free wall end with no other wall, exit, stairs or floor seam near it, each pair of walls that nearly meet (closer than 2 yalm but not joined), walls under 2 yalm and floor pieces or parts narrower than 1 yalm; it is advice, `drawcheck` decides. `svgq --help` has the options.

First look at every image in `gallery/` with its caption. Then make one pass over the whole map, two cells at a time (`ximap crop <zone> <map> A-1 B-2 --zoom 2 --maps walls:all,height,steps,original`), noting what you see, how the game map draws it, and which traced lines to keep, cut or add. Then go closer where something is unclear: every room in the brief's Rooms table, every floor behind a door and every approach beyond an exit.

## What you draw

Draw in `out/drawing.svg`, the writable copy `agent-in` made of the file you start from, and keep its size, viewBox and styles. Group what you draw by place, the way a person would name it: one top-level group per area (a square, a street, a shop, a guild), holding that area's floors, walls and ledges together.

```xml
<g id="woodworkers-guild" data-name="Woodworkers' Guild">
  <rect id="floor-149" data-layer="interiors" class="rm-s-detail" x="1200" y="640" width="96" height="64"/>
  <polyline id="wall-388" data-name="north wall" class="rm-s-wall_built" points="1200,640 1296,640 1296,704"/>
  <line id="ledge-232" class="rm-s-wall_built" x1="1200" y1="720" x2="1296" y2="720"/>
</g>
```

- The group's id is a short slug, its `data-name` the readable name. Take names from the game map, the brief or the notes; where a place has none, describe it (`north-stairs`). The prepared groups `room-<sub-area>` are the rooms of the brief: rename one when you know its name, and put the rooms, walls and street in front of one building together where that reads better. Remove groups you leave empty.
- Each piece is `floor-<n>`, `wall-<n>` or `ledge-<n>`, with a number used once in the file. A ledge is the line of a cliff edge, or of a walkway that drops suddenly. Add a `data-name` where a piece has a name people would use. On a rerun keep the ids of the pieces you keep.
- A wall two areas share goes in one of them, once.
- The pieces stand directly in the area's group, in any order: `compose` stacks them by their layer. The layer is `data-layer`; a floor without it is on `floor-L0`, a wall or ledge without it on `walls`.

| `data-layer` | what is on it | classes |
|---|---|---|
| `floor-L0`, `floor-L1`, ... | the floor of each level, walked on or not, simplified and filled | `rm-f-floor_built` (towns, dungeons), `rm-f-floor_field` (fields) |
| `context` | faint surroundings outside the walkable floor: a neighbouring road, a gatehouse | `rm-f-*` fills |
| `interiors` | rooms (shops, inns, houses, stables) and floor behind doors, each as one faint outline of its real floor, open at each of its doors and nowhere else, with nothing inside it | `rm-s-detail` |
| `walls` | the edges of the floor, and ledges | `rm-s-wall_built`, `rm-s-wall` or `rm-s-water_edge` (see "Lines follow the floor") |
| `walls-hidden` | level-0 edges that run under an upper floor (dashed by `compose`) | as `walls` |

The rules below name a layer where they say "in `walls`" or "in `interiors`".

### Shapes and numbers

- Draw a thing as the simplest shape that fits: `<rect>`, `<polygon>`, `<circle>`, `<ellipse>`, `<line>`, `<polyline>`, or a `<path>` with arcs (`A`) for a round wall. A rectangular room is a `<rect>`; one that stands at an angle is a `<polygon>` with four points (no `transform`). A round tower is a `<circle>`, not a ring of short lines. Use a free path only for a shape that is none of these.
- Put points on whole px, and give walls that meet the same point. Use a fraction only where a whole px would bend a straight line or open a gap.

### Lines follow the floor

Look at the floor beside a wall in the texture map before you draw it:

- **Brick, tile, planks, cut stone**: someone built the wall. Its line is probably straight or a regular shape. Use `rm-s-wall_built` with rectangles, polygons, ruled lines or arcs. `compose` leaves these lines as you draw them.
- **Rock, sand, grass, snow**: nothing built the edge. Its line is probably not a regular shape. Use `rm-s-wall` (`rm-s-water_edge` along water) and follow the natural edge with a few well-placed points, uneven in length and angle. `compose` gives these lines a hand-drawn wobble, so draw the shape, not the jitter.

This is a judgement for each stretch of wall, not a rule for the whole map: a town has cliffs, and a cave has built halls. The height map has the last word on where the edge runs.

### Floors and levels

- Floor nobody walks is floor. A fountain's basin is part of the square round it: no hole. A planter or plinth in the street is street. The strip behind a counter is part of its shop's outline in `interiors`.
- Do not draw water. The decorator draws it under your floor. Draw the floor and walkways over it, and the walls along its edge; water in `drawing.svg` is a structure error.
- Level 0 is the lowest floor. Each level is its own layer (`data-layer`), not a group: groups are areas. An upper level (a walkway, a bridge, a crossbar over a street) goes on `floor-L1` and so on, in the group of its area, drawn as its own shape over the street.
- The street's edge that runs under an upper floor goes in `walls-hidden`, not `walls`. Draw it all the way across: `compose` dashes it, so the bridge reads as crossing over the street.
- Cliff edges and pathways that drop suddenly are walls. From above, two floors can look like one connected path while the height map shows a big drop between them (the side of a gallery or bridge over the street, the edge of a terrace). Where a floor you walk on drops by more than the climb (1 yalm), draw the edge along its whole length: drawcheck lists every stretch where a floor drops to another level with no line. Best draw the edge of a gallery or bridge solid, in `walls`, also where the street's dashed edge runs under it; a dashed line in `walls-hidden` counts as drawn too.
- Leave the edge open where you can walk on at the same height: at a stair or a ramp, at a door, and where another walkway joins. A rise with no wall (a flight, a ramp) is plain floor.
- This is about floors, not objects. A door post, a sign, a porch roof, a kerb, a counter or a planter never needs a line, however tall, and gets none. A low terrace outside rooms (a step of about 0.5 to 1 yalm) may get a line in `walls` if it is significant enough; it never needs one.
- Where the floor drops into a sunken channel or court (the height map steps down, the texture map shows a kerb or wall), draw the channel's walls as their own long lines in `walls`. Each of the channel's two long walls is one line from end to end. Where a bar crosses the channel, the wall goes on under it in `walls-hidden`; do not break it into pieces between the bars.
- A bar the brief marks as crossing the street is a plain bar in `floor-L1` from one side to the other, square to the street, the width the texture map shows. Do not follow its outline step by step.
- Rooms are not street. The brief's Rooms table gives each room's floor area, height, box, the layer that shows it and the doors that open on it. Find the room's floor in that layer's texture map and draw its real outline, one outline per room, in `interiors`. The `sub_area` boxes in `features.geojson` are trigger boxes, not rooms: do not draw them. Rooms stacked one above another (a shop over a shop; the brief's Rooms table shows them sharing a box) get ONE outline: the union of their floors, drawn once. Two outlines crossing each other read as a mess. Only when their shapes differ a lot (one room much smaller than the other, or set well apart) does each get its own outline.
- A room is one outline, open at each of its doors and nowhere else: leave a gap in the outline as wide as the door's box, in its place, and close it everywhere else. drawcheck counts an outline open only at doors as closed; it refuses an outline open anywhere else, and warns where an outline runs across a door. A room is otherwise empty: its walls and floor. Draw nothing else in it: no counter, shelf, rail, stair, raised floor or ledge, on any layer. drawcheck refuses an open line or a second shape in a room.
- Floor the brief lists as behind a door (a back passage, yard or stair down behind shops) goes in `interiors` too, as one outline open only at its doors, unless the game map draws it as street. Leave it out of `floor-L0`. Its outline is its edge: it needs no walls.
- Follow the doors: a room, the passage behind it, a stair down and the room below it form one chain the reader must be able to follow, with an opening at each link.
- Floor the brief lists as past an exit is the way on beyond the zone line: a road, a bridge, a stairway. Draw it faintly in `context`, for its whole length as the texture map shows it. Not past a `residential` exit (the brief's Exits table says "the Mog House"): it leads to the Mog House, not a road, so draw nothing past it, in `context` or anywhere. Other unreached floor is not walkable: leave it out (roofs, closed ledges) unless the game map draws it.
- A thin block with only a narrow band of floor round it (under 2 yalm) is a wall: draw it as one line in `walls`, not as two walls with floor between. Leave it out if it is only an object (a stall, a sign).

### Simplify

This is the point of the drawing. The gallery shows how. The traced lines are simplified already: you simplify them by cutting, never by moving them. The rules below on straight runs, directions and whole px are for the lines you draw yourself.
- Rule built walls as straight runs with clean corners. Draw one line where the height map has a ragged edge.
- In towns and dungeons, a street wall is one long straight line fitted to its edge, not every step in it. At least half of the wall length should be in straight runs of 8 yalm or more.
- In towns and dungeons, runs within 10° of the street's main directions go exactly on those directions.
- Leave out a nook or bump under 1.5 yalm deep or under 2 yalm wide.
- Leave out holes in the floor under 9 yalm² (posts, planters, kerbs, railing bases). They are not walls. Larger floor nobody walks (a basin, a big planter) is floor too: no hole.
- Along natural edges keep the natural shape, smoothing nooks under 1.5 yalm.
- Aim for under 40 wall vertices per 100 yalm of wall, and under 10% of wall segments shorter than 1 yalm.

You may write throwaway scripts in `scratch/`, for example to copy the traced lines you keep from `walls.svg` into `out/drawing.svg` or to write the SVG from the runs you chose. A traced line goes in as it is: its `d` unchanged, in the group of its area, with an id unused in your file (`wall-<n>`, or `ledge-<n>` for a cliff edge or a drop), `rm-s-wall` in place of `rm-s-wall_built` along a natural edge, and `data-layer="walls-hidden"` where it runs under an upper floor. Its `data-h` may stay. For changes to a drawing you have (removing, reshaping and adding pieces), use `svgq rm`, `set` and `add`, not a script. Start from `measure outline`, then choose the lines yourself, the way the gallery's artist would: a traced outline is a measurement, not yet a drawing. Name each script in `out/notes.md`.

### Doors and exits

- At every door in `features.geojson` (the brief's Doors table), leave a plain opening in the wall or the room's outline, as wide as the door's box and in its place. Draw no symbol in it: the decorator puts one in every opening. drawcheck refuses a wall that runs through a door's box by more than 0.5 yalm.
- Leave the wall open across every exit (zone line) that leads out of the zone. No wall run may cross it.

## Order of work

1. Level-0 floor.
2. Upper floors.
3. Walls: the traced lines you keep, then the ones you add, with the hidden walls under upper floors.
4. The openings at doors and exits.
5. Rooms and floor behind doors (`interiors`), and the approaches beyond exits (`context`; none past a residential exit).

## Checking and revising

```
mapgen drawcheck <map>                       # writes agent-in/drawcheck.md: one line per problem, with its place and crop
mapgen compose <map> --preview --no-labels   # writes agent-in/preview/map.png and prints a free geometry check; 3 per round
```

`drawcheck` compares your drawing with the measured floor, which you do not have: its errors and crops tell you where you are off. `drawcheck.md` is short: one line per error and warning, and under `edge covered` and `no roofs` one line per stretch of uncovered edge and per roof piece, each with its box and crop in `views/drawcheck/`. `drawcheck-details.md` has the measures and the floor nobody walks; open it only when a line is not enough. Each run is one of your 3 rounds, so draw the whole map before the first. Before a round, `svgq lint` lists loose ends, near-misses, stubs and slivers, and `svgq diff` what you changed since you started, by id; on a send-back or for a `fix` note, make the changes with `svgq rm`, `set` and `add` and check them with `svgq diff`. Fix every error, every listed stretch and piece; read every warning. `compose --preview` does not count as a round, and it prints drawcheck's geometry errors (coverage, spill, walls, edges, ledges, rooms, exits, doors), without crops or warnings. You have 3 per round: use them to look at the drawing between rounds, not to search for where a check stops failing. drawcheck's report also lists the floor nobody walks, with how much of it you drew, and the share of your coordinates on whole px (for information). Its main limits:

| check | limit |
|---|---|
| coverage | your floor holds at least 97% of the measured floor (walked on or not) shrunk by 0.5 yalm, per level |
| spill, no roofs | under 2% of your floor lies more than 1 yalm outside the measured floor; no piece of it over 4 yalm² (each such piece is listed) |
| walls on the edge | 95% of wall points within 1 yalm of the measured edge or of a height step over 0.5 yalm outside rooms, none over 2.5 yalm |
| edge covered | 95% of the measured edge within 2 yalm of a wall, an exit gap or the outline of a closed shape in `interiors`; every stretch further than that is listed |
| ledges | where a walkway or terrace drops by more than the climb to another level beside or under it, outside rooms, a line in `walls` or `walls-hidden` within 2 yalm; every stretch of 2 yalm or more without one is an error. Edges where a stair, ramp, door, room or walkway joins at the same height need none, and small objects (posts, signs, porch roofs) are never asked for |
| rooms | at least 85% of each room's floor (with the part behind its counter) inside a shape in `interiors` that is closed, or open only at doors; under 10% of the `interiors` shapes where there is no room or floor. Rooms the notes exclude are not expected |
| walls and floors | no door symbol, stencil, block or decor anywhere |
| empty rooms | no line or shape inside a room besides its own outline; `interiors` holds outlines closed everywhere but at doors |
| exits, doors, markers | as above: no wall across an exit or through a door; home points, waypoints and survival guides inside your floor |
| levels | no level-0 wall over 1 yalm long inside an upper floor in `walls`: move it to `walls-hidden` |
| long walls, crossings | warnings: under half the wall length in runs of 8 yalm or more (towns); a street edge under an upper floor not in `walls-hidden` |

Then look at the preview beside the texture map, the game map and the gallery. Ask whether it reads like the game map and the gallery, hand-drawn and simple, with the levels clearer. Look at the same region (`ximap crop ... --maps map,texture,original-overlay`). Revise, and run both again. Stop after 3 rounds of `drawcheck`, or when a round changes nothing. Do not spend a round only to confirm that nothing changed: `agent-out` runs the check once more itself, uncounted, on `out/` as you leave it, and that run decides.

## Starting from a failed attempt

If `previous/` exists, an earlier attempt failed `agent-out` and you are its send-back. `drawing.svg` here is that attempt's drawing, `previous/notes.md` its notes, `previous/findings.json` its findings and `previous/drawcheck.md` its last check report (its crops are gone). Your rounds start afresh. `out/drawing.svg` is already a writable copy of it. Read the report and the feedback in your prompt, and fix what they name; do not redraw the map from nothing. Carry over the notes and findings that still hold into `out/`.

## When you finish

- `out/drawing.svg` passes `drawcheck` with no errors.
- `out/notes.md` lists the notes for this map and what you did with each, what you were unsure of (regions to look at again), the rounds you used, and the scripts you wrote in `scratch/` with what each does.
- `out/findings.json` (optional): what the owner should decide or know and what the decorator must know, a list of `{"id", "text", "applies_to"}` (`applies_to` an object such as `{"box": [u0, v0, u1, v1]}` in px where it has a place: the review sheets crop it). It goes into `cartographer.status.json`, and the decorator reads it in its brief. Never write a notes file: notes are for people and the reviewer.

People review the result before it is used. Someone else runs `agent-out --role cartographer` to take your drawing into the map's folder; its own `drawcheck` run on `out/` as you leave it decides, so leave `out/` as the version you mean. Do not run it yourself.
