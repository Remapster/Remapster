# zones

One directory per zone, with fixed file names, so tools and people find a zone's data without a lookup. mapgen's spec defines it: [docs/mapgen/SPEC.md](../docs/mapgen/SPEC.md), sections 4 and 5. Add new names here when a step starts writing them.

```
zones/world.json             the tree of regions, the name of every zone, and the theme of some (docs/zone-data.md, which also has most of the zone files below)
zones/version.txt            the number of this set of maps, a plain number: whoever publishes a new set, in the addon or as DATs, makes it one
                             higher first. It is the fourth number of the addon's version
zones/water-names.json       where the names of seas, rivers and lakes may stand, measured by hand, for the decorator (SPEC 39)
zones/<zone>/                zone-wide files (npcs.json, icons.json: names reserved)
  markers.json               what is placed by hand and is not an exit
  exits.json                 the exits placed by hand, and where they lead
  jumps.json                 the places that players are carried between, where a zone has them (SPEC 58)
  exits.generated.json       the exits tools/gatherers finds in the game's files; a new run replaces it
  seen.json                  what the old addon's debug mode saw in the game
  moving.json                what moves in the zone and the addon draws as it stands in the game, such as a drawbridge
  moving.generated.json      where each of them is; a new run of tools/gatherers/moving.py replaces it
  geometry_patch.json        what the editors changed in the cut of the zone, and the maps that the game does not have, from 101 (`mg cut`, SPEC 32)
  first-addon.json           the first addon's own file of the zone, with comments: its maps, with the names of the hand-drawn pictures and where they
                             lie, and its markers. Only mapgen reads it. Nobody edits it: the markers that count are in markers.json and exits.json
  floors.json                the floor boxes made by hand
  zone.json                  the zone's maps: the game's id, the level, name, Remapster's number and picture, or none; and the
                             editors' marks, "same_as", "part_of", "empty", "alternate_of", and "frame", a place and scale of our own
                             in place of the game map's (SPEC 32, 46; `mg zones` writes it and keeps what they wrote).
                             "decks", of a zone, says by boxes which map the player is on, only where the game's number is wrong or missing (SPEC 32).
                             "same_as" with a "frame" is a copy of a drawn room at another place of the zone, such as an arena that is there
                             three times; "decks" has a box round each (SPEC 32)
                             "level" is the storey a map lies on, 0 the lowest. To correct one: `mg levels 9/2 --set 2`, or type the
                             number and "level_by_hand": true, which no tool changes. Then `mg levels 9` numbers the zone's other maps
                             to fit and names the maps that need `mg title` and `mg compose` (SPEC 43)
  review.json                the zone review's findings, in a zone with several maps (SPEC 33)
  reports/zone-reviewer.md   the zone reviewer's report: what it is unsure of, for the editors
  debrief.json               what got in the way of each run, one entry per run, for the people who keep mapgen going (SPEC 34)
  mapgen-artifacts/          the zone review's, as the maps' below
  zone-reviewer.history.json what the zone reviewer's sessions did, as <role>.history.json below
zones/<zone>/<id>/           per-map files; <id> is the number the game gives the map, 0 in most zones with one map (9/3 is
                             zones/9/3; Remapster's number for it is in zone.json);
                             L<k> below is the 0-based level (0 is the lowest floor)
  frame.json                 the map frame: record, `s` (map units in a yalm), bounds, grids, levels
  heightmap.L<k>.webp .json  height per level, 8-bit gray stored as RGBA; the sidecar holds that level's min and max in yalm
                             (compose's tone source, for every map; a map with trim.json also has a map per trim, below)
  heightmap.unreached.webp .json  the same for large floors that nobody gets to, where a map has some
  trim.json                  the surveyor's trims, and the geometry each removes (SPEC 16)
  <role>.feedback.json       the editors' feedback for the surveyor, cartographer, decorator or reviewer on this map (SPEC 18, 21)
  <role>.status.json         that role's state, decisions, handoff to the later roles, approvals and history
  findings.json              every finding of the reviewer on this map, with its history and the roles' answers (SPEC 27)
  <role>.history.json        what each session of the role did, chose and found worth repeating; mg only appends (SPEC 34)
  reports/<role>.md          the role's report, for itself and for the editors, from its last run
  mapgen-artifacts/          from the map's last run, for whoever wants them; nothing reads them but the next run's roles, if they like (SPEC 34)
    run.json                 the run's record: each session's tokens, time and cost, each step's seconds, the reviews; what is in <role>/
    <role>/...               the scripts and data files the role made for itself
  walkable.geojson           walkable pieces, interiors, water, unreached components (map units)
  edges.geojson              outline and inner edges
  features.geojson           doors, zone lines, lifts, the rooms' boxes, markers
  stops.geojson              unseen walls and drops: where people are stopped (SPEC 53); not there for a map set up before 2026-12-29
  reachable.geojson          the part of walkable.geojson that people get to from the exits (SPEC 54); not there for such a map either
  drawing.svg                the cartographer's drawing: 2048 px, pieces grouped by area (SPEC 25)
  decor.svg                  the decorator's drawing: water, landmarks, decorations
  alternate.patch            of an alternate, a map marked "alternate_of" in zone.json: how its drawing.svg and decor.svg differ from
                             the original's. Those two are built from it (`mg build`) and not in git. After an edit in them:
                             `mg patch <map>`, then commit the patch (SPEC 46)
  .gitignore                 of an alternate: names the built files
  labels.json                the decorator's labels (ornament entries; in px when it says "units": "px"). "by_hand": true is on
                             what an editor changed (`mg edit`), and "removed" has what one took off the map; both stay (SPEC 50)
  ornaments.json             the map's labels and ornaments (docs/ornaments/format.md), for a map that has the file or settings.json
  title.json                 the map's title: texts, size and place as `mg title` found them, and `by_hand`, which is the
                             editors' and goes first (SPEC 43); map.svg has a title only by this file
  compass.json               the same for the compass, as `mg compass` found its place (SPEC 45)
  signs.json                 the signs at many ways into one zone, and their box, where a map has them (`mg signs`, SPEC 57)
  settings.json              the editors' settings for this map: params, hidden, seeds, block, sea_as (tools/mapgen/README.md); some maps have one
  map.svg                    the composed map, committed after review
  map.png                    map.svg rendered by compose                not in git (rebuilt)
  renders/map.webp           the composed map with the letters at its edges, 2048 px: the picture the pull requests
                             show (`mg picture`). Nothing else stays in this folder (SPEC 21, 48)
```

Rebuilt from the DATs, so never here: they go to the map's cache folder in the work root, `<work root>/cache/<zone>/<id>/`
(`python -m tools.mapgen workdir` prints the work root; docs/mapgen/SPEC.md section 24):

```
  texturemap.L<k>.webp .json textured top-down render per level (Square Enix data)
  texturemap.full.webp .json the same with no cut
  gamemap.webp .json         the game map, decoded
  extract/                   the replay of trim.json: heightmap.<trim> and texturemap.<trim> per trim; floor.geojson,
                             the floor nobody walks (SPEC 18); water.webp .json, the water seen from above (SPEC 23);
                             walls.svg, the wall lines traced from each trim's geometry (SPEC 30)
```

Rules:

- **Map directories.** Every per-map file goes in `<id>/`, even for a zone with one map. Until 2026-12-22 the folders were `map<n>/`, with Remapster's number.
- **Images.** Every image here is lossless WebP. Any image over 16383 px a side (in practice the texture maps at scale 3 and below) is tiled as `<name>.<row>_<col>.webp`, for example `texturemap.L0.0_1.webp`, and its sidecar lists the tiles. Every image but `renders/map.webp` has a sidecar `<name>.json` with its frame and resolution, and for a height map that level's min and max height in yalm.
- **Levels.** A level with no floor gets no file of any kind.
- **Committed**: `zone.json`, `frame.json`, the geojsons, `trim.json`, the feedback, reports, status and findings files, the height maps, `drawing.svg`, `decor.svg`, `labels.json`, `title.json`, `compass.json`, `signs.json` and, after review, `map.svg` and its picture `renders/map.webp`. The steps write them deterministically (sorted keys, floats rounded to 3 places, the same WebP settings), so a rerun leaves no diff. Nothing here shows the hand-drawn maps, but the paper under the maps is Spalose's. The maps and the map data, with the data and text files in `mapgen-artifacts/`, are under [the licence of the art](../ART-LICENCE.md), the scripts in `mapgen-artifacts/` under that of the code.
- **Writes** go through a temporary file and a rename, so a file made read-only through a hardlink (the role's sandbox) can still be replaced. `tools/mapgen/imgio.py` reads and writes the images; `zone_dir()` in `tools/mapgen/bundle.py` is the one place that turns the map's number into its folder.
- **Caches and runs.** Collision triangles, Recast spans, renders and the extraction go to the work root's `cache/<zone>/<id>/`; the roles' sandboxes, check output and run reports to its `runs/<zone>/<id>/`. Not here.
- **Zones without a map folder.** A zone that only shows the drawings of other zones, such as some of the ships, has a `zone.json` that says so (`same_as`), and no `<id>/`.
- **The first addon** loads nothing from here. It is not in this repository, nor are its pictures. Of its data this has each zone's `first-addon.json`, and `zones/first-addon.no_map.json`, what it showed in a zone without a map.
