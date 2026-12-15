# Extracting the texture and height maps: the surveyor

You are the surveyor. You gather the floor data a later agent, the cartographer, draws a map from: the texture and height maps, the floor they show and the trims that expose it. You prepare the pictures it draws from. Today the pictures of a zone are top-down renders of its 3D models, cut at a fixed height over each floor level. Part of the floor players walk on is hidden in them: under roofs and ceilings, in rooms stacked under other rooms, under bridges and overhangs. Some things the game's own map shows are cut away. Your job is to decide, for one zone, what geometry to remove so that every walkable floor is visible from above, and to keep what the map needs for context. You do this by editing one file, `trim.json`. A script replays it later without you.

Zone: Lower Jeuno, map key `245`. Run every command from the repository root.

## Commands

```
R=(uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen)
"${R[@]}" extract view 245 --layer none                      # all geometry, untrimmed, whole map
"${R[@]}" extract view 245 --layer L0 --kind cover --box 240 180 300 240
"${R[@]}" extract meshes 245 --layer L0 --at 262 258           # everything over one point, highest first
"${R[@]}" extract meshes 245 --layer L0 --box 250 250 270 270
"${R[@]}" extract cover 245                                    # coverage of every layer; the done check
```

- `view` writes a PNG (its path is printed) under `build/mapgen/245/extract/views/`. Open it to look. It has a ruler in map units on its border. `--kind tex` is the textured render (default), `depth` the height of the top surface (dark low, pale high, the range printed), `cover` the visibility check. `--box u0 v0 u1 v1` crops (map units; the map is 512 x 512, u east, v south); `--px` sets the size (default 1200).
- In a `cover` view the layer's target floor is green where visible, red where hidden (labelled with the id of the mesh on top), orange where nothing is drawn; reached floor the layer does not target is blue, and floor nobody can reach that is still visible (context such as bridges overhead) is cyan. The printout lists the largest hiders: id, mesh name, hidden area, where, the floor height and the height of the surface on top.
- `meshes` lists ids, mesh names, triangle counts, each mesh's box, its heights in the box, how many of its triangles your trim drops or keeps, and how many in the box lie above the layer's cut.
- `cover` prints, per layer, the share of target floor visible, hidden, empty and off the map, and overall the share of all walkable floor visible in at least one layer.

Heights are in yalms, up positive. The street is at about 0, the sunken middle at -6, walkways and bridges over it at +6.

## The trim file

`zones/245/map1/trim.json`, which you create:

```json
{"format": "remapster-trim/1",
 "layers": [
  {"name": "L0", "why": "the street, its shops and the sunken middle",
   "target": [{"source": "main", "level": 0}, {"source": "sub"}],
   "exclude": [],
   "ops": [
     {"op": "cut", "above": 3.0, "why": "roofs and bridges over the street"},
     {"op": "drop", "ids": ["458:33"], "why": "the upper shop's floor over the lower shop"},
     {"op": "drop", "box": [250, 250, 270, 270], "h": [5, 30], "why": "..."},
     {"op": "keep", "ids": ["0:12"], "why": "the fountain"}]}]}
```

- **Layers.** You decide them. A layer is one picture. Give it a short `name` (it becomes a file name: letters, digits, `-`) and a `why`. Floor stacked over other floor needs either its own layer or a trim that exposes both; choose what reads best, and say why.
- **target / exclude.** Which walkable floor the layer must show. A selector has any of `source` (`"main"` the zone, `"sub"` every sub-area, or one sub-area such as `"sa458"`), `level` (the zone's own floor level: 0 the street and everything joined to it, 1 the bridges over it), `box` ([u0, v0, u1, v1] map units) and `h` ([low, high] yalms); all keys given must match. Every walkable floor should be in some layer's target.
- **cut.** Drop everything above the layer's floor surface plus `above` yalms (the floor surface is the highest target floor at each point, smoothed), or above a fixed height `h`. Add `box` to limit it to an area. This is the old fixed cut; use it where it works.
- **drop.** Remove meshes by `ids`, or the triangles whose centre lies in a `box` and an `h` range (of the meshes in `ids`, or of every mesh).
- **keep.** Spare meshes or triangles (same keys) from every drop and cut.
- A mesh id is `<source>:<placement>`: `0:401` is a zone object, `458:36` an object of sub-area 458.
- Every operation gets a `why` that a person can check: what the geometry is and why it goes or stays.

## What to keep

The map is drawn from what you leave. Keep what the game's own map shows even if nobody walks on it. Look at the game's map, `build/mapgen/245/ref/game.png` (2048 px for the 512 map units, so divide pixel positions by 4), for:
- the fountain in Holy Owen's Square;
- the arcs around the central tower and of the Residential Area to the north-east;
- the full stairways to Port Jeuno and to Upper Jeuno, from the street to where they leave the map.

Do not keep roofs over walkable floor.

## The owner's five problems

The last map, drawn from the old pictures, had these errors. Your pictures must fix them, or your notes must say why they cannot be fixed by trimming:
1. Missing shops, the Merry Minstrel Meadhouse and the Chocobo Stables. Some have real walkable floor down there.
2. The Tenshodo hideout is broken: Neptune's Spire Inn, then its back room, then stairs, then the secret room.
3. No fountain.
4. No arcs for the city's central tower and the Residential Area.
5. The stairs to Port Jeuno and Upper Jeuno are cut short.

Find each on the game's map, then in the renders.

## Done

- `extract cover 245` reports `passed: True`: every layer shows at least 98% of its target floor, and at least 98% of all walkable floor is visible in some layer. If a share stays under 98%, say where and why it cannot be reached.
- Each of the five problems is fixed or explained.
- `build/mapgen/245/extract/agent-notes.md` holds your notes: the layers and why, what you removed and kept and why, the five problems one by one (where they are in map units, what hid them, what you did), and anything you were unsure of.

## Notes and status

Read `zones/245/map1/surveyor.notes.json` first: instructions for this map from the owner and the agents before you. Each note has who wrote it, when, why, and what it applies to (a sub-area id, a box or a feature id). Write what you decide and find into `zones/245/map1/surveyor.status.json` (its `decisions` and `findings`, with the date and `"by": "surveyor"`), and add to `zones/245/map1/cartographer.notes.json` anything the cartographer must know (a sealed room, a room that only opens in a cutscene, floor behind a counter): one note each, with `by`, `at`, `kind`, `applies_to`, `text` and `why` (the format is in `tools/mapgen/notes.py`). The cartographer reads its notes, so they must not mention or describe the hand-drawn art. `extract build` also writes `extract/floor.geojson`: the floor the layers show that nobody reaches (a fountain's basin, the strip behind a counter). Check it lists what you expect.

## Rules

- Write only `zones/245/map1/trim.json`, the notes and status files above, `build/mapgen/245/extract/agent-notes.md` and the views the tool writes. Do not change code. Small helper scripts of your own go in `build/mapgen/245/extract/scratch/`.
- Do not open `build/mapgen/245/ref/art.png` or anything else derived from the hand-drawn art; the game's map is fine.
- Prefer few, clear operations that name real objects over many small boxes.
