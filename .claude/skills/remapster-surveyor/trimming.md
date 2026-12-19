# Extracting the texture and height maps: the surveyor

You are the surveyor. You gather the floor data a later agent, the cartographer, draws a map from: the texture and height maps, the floor they show and the trims that expose it. Today the pictures of a zone are top-down renders of its 3D models, cut at a fixed height over each floor level. Part of the floor players walk on is hidden in them: under roofs and ceilings, in rooms stacked under other rooms, under bridges and overhangs. Some things the game's own map shows are cut away. Your job is to decide, for one map, what geometry to remove so that every walkable floor is visible from above, and to keep what the map needs for context. You do this by writing one file, `out/trim.json`. A script replays it later without you.

Your sandbox is `<work root>/runs/<zone>/map<N>/survey-in/`, the path in your prompt; `<map>` is the map key (`245`, or `151_1` for the first map of zone 151, which is `151/map1`), and `<sandbox>/mg workdir` prints the work root. Everything you write goes in it.

## Commands

`mapgen` means `<sandbox>/mg` (`mg.cmd` on Windows), the wrapper `agent-in` put in your sandbox. It works from any folder, so never `cd` first. A scratch script runs as `<sandbox>/mgpy scratch/<script>.py`, with every package the pipeline uses.

```
mapgen extract view <map> --layer none                        # all geometry, untrimmed, whole map
mapgen extract view <map> --layer L0 --kind cover --box 240 180 300 240
mapgen extract meshes <map> --layer L0 --at 262 258            # everything over one point, highest first
mapgen extract meshes <map> --layer L0 --box 250 250 270 270
mapgen extract cover <map>                                     # coverage of every layer; the done check
```

- Each tool reads your `out/trim.json` once it exists (it prints the trim it read on its first line), and the map's approved trim before that.
- `view` writes a PNG into your `views/` and prints its path. Open it to look. It has a ruler in map units on its border. `--kind tex` is the textured render (default), `depth` the height of the top surface (dark low, pale high, the range printed), `cover` the visibility check. `--box u0 v0 u1 v1` crops (map units; the map is 512 x 512, u east, v south); `--px` sets the size (default 1200).
- In a `cover` view the layer's target floor is green where visible, red where hidden (labelled with the id of the mesh on top), orange where nothing is drawn, grey where nothing is drawn even untrimmed (collision with no visual mesh, such as a gangway: no trim can show it, and the shares leave it out); reached floor the layer does not target is blue, and floor nobody can reach that is still visible (context such as bridges overhead) is cyan. The printout lists the largest hiders: id, mesh name, hidden area, where, the floor height and the height of the surface on top.
- `meshes` lists ids, mesh names, triangle counts, each mesh's box, its heights in the box, how many of its triangles your trim drops or keeps, and how many in the box lie above the layer's cut.
- `cover` prints, per layer, the share of target floor visible, hidden, empty and off the map, and overall the share of all walkable floor visible in at least one layer.

Heights are in yalms, up positive. `frame.json` holds the map's scale and levels.

## What you have

| file | what it is |
|---|---|
| `surveyor.notes.json` | instructions for this map from the owner. Read it first. A person's note is in their own words, as written: its box is in map units, and a place its words give may be in map units or in px of the 2048 px map (divide by 4); it says which, or read it against the box. A note of kind `fix` is a problem the reviewer found in the finished map (SPEC 27), its box in px of the 2048 px map (`"units": "px"`; divide by 4 for map units): fix each one and name its id in a finding |
| `trim.json` | the map's previous trim, if there is one. `agent-in` puts a writable copy of it in `out/trim.json`: revise that one in place |
| `previous/` | only on a send-back after `agent-out` refused an attempt: `trim.json` here is that attempt's trim, and `previous/` holds its `notes.md` and `findings.json`. Start from them and fix what the feedback names; carry over what still holds into `out/` |
| `gamemap.webp` | the game's own map, 1 px per map unit. The sidecar's `shift` says how far it is off the data: sample it at (u + dx, v + dy) |
| `frame.json` | the map's frame: scale, levels, the client records |
| `skill/` | these instructions |

## The trim file

`out/trim.json`:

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
     {"op": "keep", "ids": ["0:12"], "why": "the fountain"},
     {"op": "scenery", "ids": ["0:88"], "why": "the city wall beyond the map's edge"},
     {"op": "scenery", "box": [244, 143, 255, 156], "h": [-10, -5], "why": "the airship's deck in the north-west dock"}]}]}
```

- **Layers.** You decide them. A layer is one picture. Give it a short `name` (it becomes a file name: letters, digits, `-`) and a `why`. Floor stacked over other floor needs either its own layer or a trim that exposes both; choose what reads best, and say why.
- **target / exclude.** Which walkable floor the layer must show. A selector has any of `source` (`"main"` the zone, `"sub"` every sub-area, or one sub-area such as `"sa458"`), `level` (the zone's own floor level: 0 the lowest floor and everything joined to it, 1 the floor over it), `box` ([u0, v0, u1, v1] map units) and `h` ([low, high] yalms); all keys given must match. Every walkable floor should be in some layer's target.
- **cut.** Drop everything above the layer's floor surface plus `above` yalms (the floor surface is the highest target floor at each point, smoothed), or above a fixed height `h`. Add `box` to limit it to an area. This is the old fixed cut; use it where it works.
- **drop.** Remove meshes by `ids`, or the triangles whose centre lies in a `box` and an `h` range (of the meshes in `ids`, or of every mesh).
- **keep.** Spare meshes or triangles (same keys) from every drop and cut.
- **scenery.** Tag meshes as scenery: context that is not part of the place (a rampart of the next zone). It renders as usual; the tag reaches the later agents, and the traced wall lines leave it out. With a `box` (and `h`) instead of `ids`, it marks the floor there as a vehicle's deck, not floor (below).
- A mesh id is `<source>:<placement>`: `0:401` is a zone object, `458:36` an object of sub-area 458.
- Every operation gets a `why` that a person can check: what the geometry is and why it goes or stays.

## What to keep

The map is drawn from what you leave. Keep what the game's own map shows even if nobody walks on it: fountains and monuments, the towers and arcs it draws, the full stairways to the neighbouring zones up to where they leave the map. Look at `gamemap.webp` (with its shift) for them, then find each in the renders. The notes may name more.

Do not keep roofs over walkable floor.

Vehicles are not floor. The walkable deck of an airship or a boat moored in the zone is reached in the bake, but the map does not draw it. Mark each deck with a `scenery` op with a tight `box` and an `h` range around the deck. Coverage then leaves it out, and the cartographer is not asked to draw it. The vehicle still renders; leave it in the picture.

## Done

- `mapgen extract cover <map>` reports `passed: True`: every layer shows at least 98% of its target floor, and at least 98% of all walkable floor is visible in some layer. If a share stays under 98%, say where and why it cannot be reached.
- Every note in `surveyor.notes.json` is done or answered.
- `out/notes.md` holds your notes for people: the layers and why, what you removed and kept and why, each note and what you did with it (where it is in map units, what hid it, what you did), and anything you were unsure of.
- `out/findings.json` (optional) holds what the owner should decide or know and what the later roles must know (a sealed room, a room that only opens in a cutscene, floor behind a counter): a list of `{"id", "text", "applies_to"}`, where `applies_to` is an object naming a sub-area (`{"sub_area": 456}`), a box (`{"box": [u0, v0, u1, v1]}`, map units: the review sheets crop it) or a feature (`{"feature": "_6j0"}`). It goes into `surveyor.status.json`, and the cartographer and decorator read it in their brief, so it must not mention or describe the hand-drawn art. Never write a notes file: notes are for people and the reviewer.

Someone then runs `agent-out --role surveyor`, which checks the coverage and replays your trim into the map's cache folder in the work root. The replay also writes `extract/floor.geojson`: the floor the layers show that nobody reaches (a fountain's basin, the strip behind a counter), and `extract/walls.svg`: the wall lines of each layer, traced from the geometry your trim leaves, which the cartographer starts from. A layer that keeps geometry nobody walks (a ground plane under water, terrain beyond the path) gets lines round it; the cartographer cuts those, so you need not trim for them.

## Rules

- Write only into `out/`, `scratch/` and `views/` of your sandbox; the tools write the views. Do not change code. Small helper scripts of your own go in `scratch/`.
- Do not open `<work root>/cache/<zone>/map<N>/ref/art.png` or anything else derived from the hand-drawn art; the game's map is fine.
- Prefer few, clear operations that name real objects over many small boxes.
