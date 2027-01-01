# The map editor: the interface

`mg edit [map ...]` starts a local server in this checkout and opens its page. This file fixes what the server, the page, compose and the agents' tools share. How to use the editor is in `docs/map-editor.md`.

| file | what it has |
|---|---|
| `tools/mapgen/edit.py` | the command, the server, its guard, the compose jobs, the lists |
| `tools/mapgen/editdoc.py` | a map's files as one state, and back; drafts; bringing a draft onto changed files. No HTTP in it |
| `tools/mapgen/editmarkers.py` | the shop and travel markers: `zones/<zone>/markers.json`, one file for all maps of a zone |
| `tools/mapgen/editwork.py` | who changed which map, and whether it was composed since. No HTTP in it |
| `tools/mapgen/editsend.py` | sending maps to GitHub as one branch. No HTTP server in it |
| `tools/mapgen/editpic.py` | the pictures of the map without what is edited live, and the drawing of one label, title or compass, with compose's own code |
| `tools/mapgen/editcompare.py` | the other pictures of a map that ours is compared with: which there are, where each lies. No HTTP in it |
| `tools/mapgen/edit.html` | the page: one file, plain JavaScript |
| `tools/mapgen/byhand.py` | the marks of what a person edited or removed, and how the agents' tools keep them |

Positions and sizes are px of the 2048 px map everywhere between server and page, but for the places of the markers ("Markers").

## What a map's files get

**`labels.json`.** An entry that a person edited or added has `"by_hand": true`. The server sets it on save, on every entry that differs from the file; the page never has to. Three more fields, each absent when it is as the style has it:

```json
{"id": "shop.gems", "type": "building", "by_hand": true,
 "look": {"size": 1.2, "opacity": 0.6, "glow": {"width_px": 3, "strength": 0.9}}, "...": "..."}
```

- `look.size`: a share of the style's size, 0.3 to 4. The smaller line below grows with it, and so does the distance from line to line. `label.wrap` stays in px.
- `look.opacity`: the opacity of the letters, 0 to 1, in place of the style's.
- `look.glow`: what its glow has of its own, any of `width_px` (0 to 20), `softness` (0, a hard edge, to 1.5: the share of the width over which it fades), `strength` (0 to 1) and `colour` (`#rrggbb`). On darker ground it is the paper round the label. A plain number, as older files have it, is a share of the usual strength (0 to 3).

**The glow** (`glow.py`) of one stencil is in `data-glow` on its `<use>` in `decor.svg`: `width_px:9;strength:1`. That of all of a kind on the map is one value beside `labels`: `"glow": {"red-arrow": {"width_px": 6}, "place": {"strength": 0.8}}`. The kind of a label is its style or type, that of a stencil its name without the number at its end; both red arrows, the key, the sack and the flame spout are `red-arrow`. Each value counts in this order: the thing's own, its kind's, the usual one of the tokens (`shading.label_glow`, `halo`, `red_arrow.glow`). `glow.merged`, `glow.full` and `glow.usual` do this, and `overKind` and `fullGlow` in the page.

What is out of range or no number stops nothing: compose takes the nearest that is allowed, or the style's, and `compose.label_problems` names it. For code: `draw.LOOK` and `glow.LIMITS` have the ranges, `draw.look_of(entry)` what counts of an entry, `compose.removed_labels(path)` the removed ids, `compose.ornaments(..., removed=ids)` the document without them, and `compose.halo` and `compose.glow_labels` take `glows` (`{ornament id: glow}`).

What a person removed is beside `labels`, whole, so that it can come back:

```json
{"units": "px", "labels": [...], "removed": [{"id": "exit.zone_line:z6e4", "...": "the whole entry"}]}
```

compose draws no label, and no generated exit label, whose id is in `removed`. The exit itself (exits.json, ornaments.json) is not touched. The key is absent when nothing was removed.

**`title.json`, `compass.json`**: `by_hand`, as they have it (SPEC 43, 45).

**`signs.json`**: `by_hand` too (SPEC 57), without what is empty in it. The page moves the signs and their box, and gives them back to the step. It sets `at`, or `number_at` where a door or an arrow of the map is the sign and only the number moves; for the box also the `size` and `lines` that it has, since those of the step can change at its next run. What a text editor wrote there besides stays. The names at vortices and Maws are labels like any other: `compose.exit_labels` gives them, and the first change writes one into `labels.json`.

**`decor.svg`** (part 3): an element that a person made or changed has `data-by-hand="1"`. One that a person removed stays where it is, with `data-by-hand="removed" display="none"`: no picture shows it, `layout.from_px` leaves it out, so compose never sees it, and an alternate's patch has it like any other line.

**The agents** leave all of it alone. `byhand.keep(old, new)` gives a labels.json with every `by_hand` entry of the old one as it was, every removed one still removed (the same id, or a new label with the same words), and says what it put back. agent-out, the seeding of exits, `fresh`, and `mg patch --update` go through it.

## The state

What the page edits, what a draft holds, and what is saved:

```json
{"labels": [ ... ], "removed": [ ... ], "title": {"at": [1024, 80]}, "compass": {"size": 0.8},
 "signs": {"signs": {"exit.zone_line:z1f8": {"at": [1110, 812]}}, "box": {"at": [300, 1800], "size": 1, "lines": 1}}}
```

- `labels`: the entries of labels.json, in its order, with their extra fields. After them come the exit labels that compose would draw by itself, each with `"_from": "exits"`. The page takes `_from` off an entry when it changes it. The server drops the others on save.
- `label.text` may be an object (`{"key": "zone.name", ...}`). `drawn[id].text` is what it says. An edit replaces it by a string.
- `title`, `compass`, `signs`: `by_hand` of the three files, `{}` when nothing is set. Absent when the map has no such file. A rebase takes each sign for itself, and the box; in `both` they are `signs.<id>` and `signs.box`.
- Later parts add keys of their own: `remarks` (part 2), `decor` (part 3), `markers` ("Markers"). The server and the page pass on what they do not know.

A new label gets the id `<type>.<slug of its text>`, with `-2`, `-3` when that is taken. Its `note` is `by hand`.

## The calls

Every call needs the header `X-Edit-Token`. The server writes the token into the page in place of `__TOKEN__`. A picture and a font have it as `?t=`; the URLs of `pics`, `before` and `after` come with it, so the page adds nothing to them. `Host` must be 127.0.0.1 or localhost with the server's port; `Origin`, when there is one, the server's own. Bodies and answers are JSON. An error is `{"error": "<a sentence for a person>"}` with 4xx or 5xx. A map in a URL is `<zone>/<id>`.

| call | body | answer |
|---|---|---|
| `GET /` | | the page |
| `GET /api/start` | | `{"maps": [Map], "open": ["230/0"], "show": "230/0" or null, "styles": Styles, "themes": ..., "css": "<tokens.css>", "drafts": [Draft], "changed": [Changed], "work": Work}` |
| `GET /api/lists` | | `{"drafts": [Draft], "changed": [Changed], "work": Work}` |
| `POST /api/who` | `{"who": "Spalose"}` | `{}`. Who is at the page: "Whose changes" |
| `PUT /api/open` | `{"open": ["230/0", "104/0"]}` | `{}`: the tabs, for the next start |
| `GET /api/map/230/0` | | Doc |
| `GET /api/others/230/0` | | `{"kinds": [Kind]}`: the other pictures of the map ("Comparing") |
| `PUT /api/draft/230/0` | `{"state": State, "base": Base, "by": "<window>", "n": 12, "over": "<rev>" or null}` | `{"saved": "<time>"}`; 409 with `{"error": ..., "other": true, "rev": "<rev>"}` when another window wrote the draft since |
| `DELETE /api/draft/230/0` | | `{}`: moved to `drafts/old/`, not deleted |
| `POST /api/rebase/230/0` | `{"state": State, "base": Base}` | `{"doc": Doc, "state": State, "both": ["shop.gems"]}`: the person's changes on the files as they are now. `both`: what both changed; the person's stays. A remark is `<role>:<id>` there |
| `POST /api/draw/230/0` | `{"labels": [entry], "title": {}, "compass": {}, "signs": {}}`, each optional | `{"labels": {"<id>": Drawn}, "title": Drawn, "compass": Drawn, "signs": Signs}` |
| `POST /api/crossed/230/0` | `{"stamp": "<of its pictures>", "arrows": [{"id": "one-way", "x": 856, "y": 998, "scale": 1, "transform": "rotate(265 900 1019)", "width_px": 4}]}` | `{"crossed": ["<path data in map units>"]}`: where the walls of that picture fade under each, `""` for none. 404 when the picture is no longer there |
| `POST /api/save/230/0` | `{"state": State, "base": Base, "compose": true, "who": "Spalose"}` | `{"doc": Doc, "job": "7"}`; 409 with `{"error": ..., "files": ["labels.json"]}` when a file is not as in `base.files` |
| `POST /api/compose/230/0` | | `{"job": "8"}` |
| `GET /api/job/7` | | `{"map": "230/0", "state": "waits" or "runs" or "done" or "failed", "seconds": 5.1, "said": "<lines>", "before": "<url>", "after": "<url>"}` |
| `GET /api/send` | | `{"maps": [{"map", "state": "ready", "saved" or "busy", "sent": null or {"url", "same"}}], "account": null or {"login", "id"}}`: "Sending". `same`: nothing changed since it was sent |
| `POST /api/account` | `{"login": "Spalose"}` | `{"login", "id"}`, 409 when GitHub does not know it or cannot be asked |
| `POST /api/send` | `{"maps": ["230/0"]}` | `{"url", "branch", "maps"}`, 409 with the reasons, a line each. The server opens `url` in the browser |
| `GET /pic/230/0/<stamp>/<name>.png` | | a picture (below), cached for good |
| `GET /other/230/0/<kind>/<floor>?t=<token>` | | one of those pictures. The browser keeps none (`no-store`) |
| `GET /asset/<name>?t=<token>` | | `CrimsonPro[wght].ttf`, `CrimsonPro-Italic[wght].ttf`, `UncialAntiqua-Regular.ttf` (in a CSS url the brackets as `%5B`, `%5D`), or a sheet of paper |

The page's Content-Security-Policy runs its own `<script>` alone: no `onclick=` in the HTML, no `eval`. Styles may be inline.

**Which window**: `by` is a random id of the window, `n` rises with each request of it. The calls for a draft and `save` take both; without them nothing is compared. A draft with an older `n` than the last of that window changes nothing (when a page closes, requests overtake each other), and a save or a DELETE leaves a draft of that window with a higher `n`. What a page could not hand over while it was closed is in the browser's localStorage, and it is sent with its own `by`, `n` and `over` when the editor opens again. `over` is the `rev` of the draft that the window loaded, from Doc or from a 409, and lets it go on from there; the calls for a draft and `save` take it. A save or a DELETE leaves the draft of another window alone, and a draft that another window's takes the place of goes to `drafts/old/`.

**Map**: `{"map": "230/0", "zone": 230, "id": 0, "name": "Southern San d'Oria", "line": "Map #1 - First Floor" or null, "number": "230_1", "theme": "default", "alternate_of": "104/0" or null}`. Only maps with a `drawing.svg` (or `alternate.patch`) and a `map.svg`.

**Draft**: `{"map": "230/0", "at": "<time>", "behind": ["labels.json"]}`. `behind`: files that changed since the draft began.

**Changed**: `{"map": "230/0", "files": ["labels.json", "map.svg", "renders/map.webp"]}`, by `git status`.

**Styles**: `[{"id": "building", "name": "Building", "type": "building", "style": null, "size": 34, "opacity": 0.85}]`. A style is a pair of `type` and `style` of an entry. For an exit: `label.exit`, `label.exit.city`, `label.exit.field`, `label.exit.residential`.

**Base**: `{"files": {"labels.json": "<sha or null>", "title.json": ..., "compass.json": ...}, "state": State}`: the files the changes began from.

**Doc**: what one tab needs.

```json
{"map": "230/0", "name": "...", "line": null, "alternate_of": null, "alternates": ["185/0"],
 "base": Base, "draft": {"state": State, "base": Base, "at": "...", "rev": "<rev>"} or null, "behind": [],
 "drawn": {"labels": {"<id>": Drawn}, "title": Drawn, "compass": Drawn, "signs": Signs},
 "generated": {"title": {"at": [1024, 80], "size": 1, "title": "..."}, "compass": {"at": [1728, 1728], "size": 1}},
 "pics": {"stamp": "ab12", "size": 4096, "below": "<url>", "below_large": "<url>", "grid": "<url>", "edge": "<url>" or null,
          "paper": {"dark": "<url>", "light": "<url>"} or null, "whole": "<url>", "css": "<tokens.css of the map's theme>", "glow": {"label": Glow, "paper": Glow, "arrow": Glow}, "line_fade": 0.5},
 "markers": {"frame": {"s": 0.8, "x": -288, "y": -272}, "markers": {"<id>": Marker}, "fixed": [Marker]} or null,
 "problems": ["<a sentence>"]}
```

`drawn` belongs to `base.state`. When the page takes the draft, it asks `/api/draw` for what differs.

**Drawn**: one thing as SVG, in map units (512 viewBox), so that the page never draws a label itself:

```json
{"text": "<text ...>", "leader": "<g ...>" or "", "arrow": "<g ...>" or "", "says": "Gems by Kshama",
 "box": [x0, y0, x1, y1], "turn": 45 or 0, "at": [x, y], "anchor": [x, y], "size": 34, "on_tint": false,
 "arrow_ends": [[x, y], [x, y]] or null}
```

`box` is the text block before it is turned, `at` the point that it turns about (anchor plus offset), both in px. For a title or compass there are only `svg`, `box`, `at` and `size`; it is null when the map has none or it is hidden. What cannot be drawn is `{"error": "<why>"}`. `arrow_ends` are its tail and its tip.

**Signs**: `{"signs": {"<id of the exit>": {"svg", "number", "box", "number_box", "at", "turn", "width", "n", "number_at", "to"}}, "box": {"svg", "box", "at", "size", "lines"} or null, "instead": ["<id>"], "arrows": ["<id>"]}`, from `signs.drawn`. `svg` is empty where a door or an arrow of the map is the sign. `to` is the name of the zone. The page shows no label whose id is in `instead`; of those in `arrows` it shows the arrow alone. Null for a map without signs, `{"error": ...}` when `by_hand` has a mistake: the page then shows the names, as compose does.

## The layers of the page

From below: `below` (all under the labels), the markers, the glow, leaders and texts (one inline SVG, viewBox 0 0 512 512, with tokens.css and the three fonts of `addons/remapster/themes/paper/paper/fonts/`), signs and their box, title and compass, the nation's banner (`paintBanners`, from the items of decor.svg, in both modes; only its glow is in `below`), `grid` (`mix-blend-mode: multiply`; on a layer round the picture, since the page cuts the box of the signs out of the picture, and Chromium on OpenGL draws nothing of an element that has a clip and a blend mode), `paper.dark` (multiply), `paper.light` (color-dodge), `edge` (no blend mode). Handles lie over all of it, in an SVG of screen px. `below` has no paper round the labels: the page draws it as it draws the glow. It shows where trees made way for labels when the map was last composed; that is right again after the next compose.

- **The pictures** are made when they are asked for: `editpic.pics` names them at once, and `GET /pic/...` answers with `editpic.path(bundle, stamp, name)`, which makes the picture first where it is missing. So the page asks for all it needs and shows each as it comes: `below` (2048 px, 0.1 to 1 s), and then `below_large` (`size` px, 0.5 to 2.5 s) over it or in its place. `whole` takes 2 to 3 s and is asked for only to compare. The server asks for the old map's `whole` before a compose, since a picture of an older map is no longer made after it. `editpic` gives the paper as a file of the repository (`assets/paper/default-dark.jpg`), for `/asset/`.
- **Colours**: a map with a theme ([S], Dynamis, Abyssea) has its own. `pics.css` is tokens.css in them, and Drawn's SVG has them too. The page takes the css of the tab that is shown, in place of the one of `/api/start`.
- **The glow**: `pics.glow` has the three usual ones, all four values, in the theme's colours. The page makes a filter for each label (`drawGlow`) over a copy of `text`: `glow` blends with `screen`, for a label with `on_tint` it is `paper` without a blend mode, the copy with `fill-opacity:1` (a faint label has as much paper), and one with a colour of its own lies in `tints`, without a blend mode too. The usual glow of a label grows by `feMorphology`, any other by a line round the letters, as in compose: that is round at the corners. The order as compose has it: paper, leaders and arrows, texts with `on_tint`, glows, the other texts. The paper is an approximation: compose takes it from the ground only, and here it lightens lines under it as well.
- **The torn edge**: outside it `edge` is opaque, `#1b1b1d`, which is therefore the ground of the page round the map.

## Comparing

Our map against one other picture of it. The page asks for the list when a map is first compared, so an editor that compares nothing reads none of this.

**Kind**: `{"id": "game", "drawn", "texture" or "height", "name": "Game map", "floors": [{"id": "L0", "name": "Level 0", "at": [x, y, width, height], "note": "<a sentence>", "url": "<url>"}], "why": null}`. All four kinds are always there. Without `floors`, `why` says for a person what is missing. `at` is where the picture lies, in px of the map; it can be larger than the map.

- **Height map**: `heightmap.L<k>.webp` of the map's folder, one for each level. **Texture map**: `texturemap.*` in the work root's cache, made smaller in memory. Both are in the map's own frame. A texture map in another scale than `frame.json` is not offered.
- **Game map**: `gamemap.webp` of the cache, else decoded from the game (`ffxi_dir`). It is moved by the shift that `refs` measures, as in `ximap`. A map with a frame of ours has none (SPEC 32).
- **Hand-drawn map**: the `image` of zone.json in the folder `handDrawnMaps`. It is placed by the transform that the old addon has for it (`bounds` in `zones/<zone>/first-addon.json`), else it lies in the frame of the game's record. A map with a frame of ours and no transform has none, since nothing says where it would lie; nor has one that shares its picture with another map and whose transform is not its frame (205/18), and one whose picture shows another part of the zone (275/2).

These pictures stay where they are. Nothing copies one into the checkout, a log or a pull request.

In the page the other picture is in `#other`, over the stage and moved with it. What shows of it is cut out in px of the screen: its half, what is right of the line, or the circle. In the half view `viewWide()` is half as wide, and a place of the right half counts as the same place of the left one (`inHalf`). The picture, the way, the line and the size of the circle are in localStorage as `edit.other`. `comparing(t)` says that nothing can be edited.

## Files outside git

`build/edit/` of the checkout, whatever `workDir` says, so two checkouts never share a draft: `drafts/<zone>-<id>.json` (`{"map", "at", "by", "n", "state", "base"}`), `drafts/old/`, `locks/` (one save of a map at a time), `open.json`, `show.json` (the map that `mg edit 230` asked for, until the page took it), `pics/<zone>-<id>/<stamp>/`, `composed/<zone>-<id>/job-<n>/` (`before.webp`, `after.webp`), `work.json` (whose changes, below), `github.json` and `sent.json` ("Sending"), `token` (kept, so that a page that was open goes on when the editor is started again), `server.json` (`{"url", "pid"}`: a second `mg edit` opens the page of the server that is there).

## Whose changes

Work is `{"Spalose": {"104/0": "saved"}}`: for each name the maps that this person changed, each `saved`, `composed`, `remarks` (nothing but remarks) or `markers` (nothing but markers, or both). The last two need no compose. The list of maps filters by it. The page sends the name of "Who are you?" as `who` with a save. It is in the browser's localStorage as `edit.by`, the same one that remarks take. A save without it is not counted for anybody.

- **Why a file of its own.** `by_hand` has no name, a commit has the name of whoever sent it, and one pull request can hold the work of both editors. So the server keeps it in `work.json`, on this computer, from the first save with a name on.
- **Work from before.** The page sends the name with `POST /api/who` when somebody says it, and when it opens and knows it already. While `work.json` has no name at all, the server then counts the files that are not committed as that person's, against the last commit. A map is `composed` if its map.svg is not committed either and is no older than the change, by the times of the files. If an uncommitted remark is new and by somebody else, two people worked here, and nobody gets any of it. The name is in `work.json` after that, so this happens once. If the wrong person said it first, delete `work.json` and reload the page as the right one: what is not committed is counted anew, the rest is lost. Work that was committed before stays unknown.
- **What counts** is read from the files each time. For every file that a person's saves wrote, `work.json` has the git blob from before the first save and from the last. The change counts while the file is not as before. If it is as before, it counts when git has the saved blob: it was committed, and this branch does not have it yet. Otherwise it was undone or dropped.
- **Composed** means that the editor began a compose after the save, or that map.svg is another one than at the save, by `mg compose` or by a pull. Not so when the drawn change is uncommitted and map.svg is as in git, since that one came without the change. A save after the last compose makes the map `saved` again.
- **Git is asked once** for all maps, with `cat-file --batch-check` and `GIT_NO_LAZY_FETCH=1`: a clone with `--filter=blob:none` would otherwise fetch each blob it lacks from GitHub.

The page keeps the filter as `edit.filter` and the list for the next map as `edit.queue`, both in localStorage. The queue is what the list showed when maps were last opened from it. If a search left only one map, the queue is the filter without the search.

## Sending

`editsend.py` puts chosen maps on a new branch on GitHub, and the browser opens GitHub's own page for a pull request from it, with title, text and the label `mapgen-pr` in the address. So it needs git and no `gh`. How it is used is step 4 of `docs/map-editor.md`.

- **The checkout stays as it is.** The commit is made with an index of its own on top of the newest `origin/master`, and pushed by its hash. No branch, index or file here changes. Only `origin/master` is fetched.
- **What goes along** of a map: what the editor and compose write (`names_of`). Another file that compose reads, such as `drawing.svg`, is not the editor's to send: with a change in one the map is refused. Reports and other files stay here. Of a zone's `markers.json` only the markers that were moved on the chosen maps go, put into master's file.
- **Refused**, with all reasons at once: a map that is saved but not composed (`editwork.uncomposed`) or composed right now, one that is on master already, one with a file in its folder that changed on master since this checkout's copy, one with a moved marker that somebody else moved too.
- **Sent and changed on.** `sent.json` has for each map the blobs and marker places that went from here. Where master has one of those, it is no foreign change, so a map can be sent again after its merge without a pull between.
- **Once is enough.** The name of the branch is made of the login and the blobs, so the same maps are the same branch, also when the connection was lost after the push. A push never goes onto a branch that is there.
- **Who.** The commit gets the login and `<id>+<login>@users.noreply.github.com`, as author and as committer. The page asks for the login once, the server gets the id from `api.github.com/users/<login>`, which is public, and keeps both in `github.json`. git's settings are not used for it and not changed. Signing in is git's own work: no password or token is read here, and one in an address is cut from git's messages.

## Markers

`tools/mapgen/editmarkers.py`. The page shows the shop and travel markers where and as large as the target `dat` draws them, and moves those of `markers.json`. What shows and how large is `assets/targets/dat.json` and `targets.add_markers`, read each time a map is opened.

- **In the state**: `"markers": {"<id>": [x, y]}`, all of the map's markers that have a place, also those that do not show, in the game's coordinates as the file has them. So a marker that nobody moved is never worked out anew. The page turns them into px and back with `frame`: `px = 4 * (s * x - frame.x), 4 * (-s * y - frame.y)`. A moved one gets three decimals, less than 0.01 px.
- **The id** is the kind, and `#2`, `#3` for more of a kind on the map, in the order of the file. The file itself has none.
- **Marker**: `{"href": "data:...", "box": [x0, y0, x1, y1], "name": "Item Shop", "layer": "shops", "also": ["138/1"]}`. `box` is in px from the place. `fixed` are ways to other maps, from `exits.json`, with their place in px as `at`. They show and do not move: exits decide on labels and signs too.
- **The save** changes the numbers of `x` and `y` in the text of the file, nothing else, also no `position` or `z`. It refuses a place off the map.
- **One file, several maps**: `base.files["markers.json"]` is the hash of this map's entries alone, so a save of another floor is no change here. Saves take turns. A draft from before the editor had markers does not count as behind for lack of that hash.
- **`also`**: the maps that have the marker too. An alternate or its original with the same kind at the same place has an entry of its own, which moves along, in the file of its zone. A map that shows this one's drawing (`part_of`) has no entry of its own.
- **A rebase** takes each marker for itself; in `both` it is `markers.<id>`. Where markers of a kind came or went meanwhile, nobody can say which one was moved: those stay as the file has them, and are named as `markers.lost.<id>`.
- compose reads no marker of this file, so a map with nothing else changed needs none.

## Part 2: remarks

`tools/mapgen/editremarks.py` reads and writes them. They are the editors' feedback of SPEC 18: `<role>.feedback.json`, one file per role, `surveyor`, `cartographer`, `decorator`, `reviewer`. Never part of the picture of the map.

In the state: `"remarks": [Remark]`, all roles together, in the order of the roles and of their files. A remark's number on the map is its place in this list, from 1.

```json
{"id": "gap-in-the-wall", "role": "cartographer", "by": "Spalose", "at": "2026-12-27", "text": "...", "pin": [1040, 900],
 "drawings": [{"shape": "circle", "at": [1040, 900], "r": 40}, {"shape": "arrow", "from": [900, 900], "to": [1000, 900]},
              {"shape": "rectangle", "box": [900, 850, 1100, 950]}, {"shape": "line", "points": [[1, 2], [3, 4]]}],
 "_more": {"...": "the remark's other fields, as the file has them"}}
```

In the file such a remark is

```json
{"id": "gap-in-the-wall", "by": "Spalose", "at": "2026-12-27", "kind": "draw", "text": "...", "why": "by hand in the map editor",
 "units": "px", "applies_to": {"box": [900, 850, 1100, 950], "cell": "H-7"}, "pin": [1040, 900], "drawings": [...]}
```

`box` goes round the pin and all drawings, `cell` is the cell of the pin. `drawings` are px in every file and every sandbox, never scaled. A remark that came another way (`mg feedback add`) shows with its box as its place, or without one, and stays as it is but for what a person changes.

A new remark's `id` starts with `_` (`_1`, `_2`, ...) until the save gives it one from its first words. `by` is needed: ask once and keep it. `at` may be absent. `pin` may be null. `drawings` may be empty. `box` (px or null) is only told: the place of a remark that has no pin. The page thins out a line drawn by hand, to within 1 px of the screen and of the map; the save rounds to 0.1 px. A remark that nobody touched is never checked, so a faulty one stops no save. The page leaves a remark without a text out of a save, or sends the one of the file in its place, and keeps it in the draft. A file of a wrong form shows no remarks, is named in `problems`, and is never written. A pin alone has a box of 32 px. The box of an `exclude`, `floor` or `review` remark is what the tools act on, and stays. The file of a role whose last remark went stays, with an empty list.

## Part 3: stencils and shapes

`tools/mapgen/editdecor.py` reads and writes `decor.svg` (and with it an alternate's patch). In the state:

```json
{"decor": {"areas": [{"id": "docks", "name": "Docks"}],
           "items": [{"id": "water.docks", "area": "docks", "layer": "water", "tag": "path",
                      "attrs": {"class": "rm-f-water", "d": "M10,20 L30,40 Z"}, "inside": null}],
           "removed": [ ... ]}}
```

- `items` in the order of the file: a later one lies over an earlier one of its layer. `layer`: water, stairs, landmarks or decorations. `tag`: use, path, polygon, polyline, line, rect, circle, ellipse, or g, whose `inside` is its content as text. A `g` moves only as a whole, by the `transform` of its attrs.
- A stencil is a `use` with `href`, `x`, `y`, `width`, `height` and `transform`. `GET /api/start` has `"stencils": [{"id": "tower", "name": "Tower", "size": [w, h], "anchor": [ax, ay], "attrs": {}, "symbol": "<symbol ...>", "glow": "paper", "kind": "tower", "kind_name": "Tower"}]`: those that a decor may use. One without a glow lacks the last three. The `symbol` of a red arrow is without its light, and `outline` is the path that this goes round. `gives_way`, beside it, lists the classes of the fills that paper takes from. `attrs` is what a new one has besides: a ship has `{"data-live": "ship"}`, since the addon shows it live (SPEC 41). It keeps this however it is moved or turned, and `editdecor.check` refuses a ship without it and anything else with it. `zones`, when there, is a list of zone numbers: the page offers that stencil on their maps only.
- `"kinds"`, also from `/api/start`: the shapes that a person can add, each with a name, layer, class, whether it is closed, and more attributes such as `data-tree`.
- Unchanged items keep their text in the file as it is. A changed or new one has `data-by-hand="1"`, and so has one that was moved to another place in the order or to another area; those that it passed have not. One that is again as it was committed, its place too, has no mark and the line of git. After a run of an agent a marked one stands where the person put it, beside a neighbour that is still there.
- `pics.bare` and `pics.lines` (2048 px, and `_large` 4096 px) are the land alone: `below` without all that comes from decor.svg, and without the paper, so they are see-through. `bare` is the ground, with the shades of the ways past the exits (`steps.gen.ways`), `lines` what lies over it, from the walls on, without the fades under the red arrows. While shapes are edited the page shows, from below: a rect of the paper (`rm-f-paper`), the items of the layer water, `bare`, the fills that give way to paper with the paper and colours round them, the light of the red arrows, `lines`, then the items of stairs, landmarks and decorations, with the css and the symbols. It is plainer than what compose makes of them (soft edges, fading water, woods full of trees, coasts as walls), and right again after Save and compose.
- **The walls that a red arrow crosses** fade in its glow (SPEC 39, `arrowfade.py`). They are in the picture `lines`, so the page gives that a mask (`fadeLines`): white, with the glow of each arrow in black, `pics.line_fade` strong, cut to the walls it crosses. Where those are the server says (`POST /api/crossed`, `arrowfade.Lines`), by the code that compose has for it, in about a millisecond for an arrow. The server keeps `lines.svg` beside the picture, so an answer is right for a page that still shows an older map. The page keeps the answers, so an undo needs none. While an arrow moves the last answer counts, which reaches 16 px further than the glow. An arrow without strength or width fades nothing.
- compose still decides what may be drawn. `editdecor.check(item)` refuses anything else: a class that is no fill or line of `tokens.css`, a colour that is not from a class (`fill` may only be `none`), an inline style, a script, a picture. So a new class of the tokens needs no change here.
- `inside` is null for all but a `g`. A moved `g` gets `transform="translate(x y)"`, and nothing else; the save puts the way into its shapes, so the new Doc has no transform. A shape has none either: move its points. A `use` may have translate, rotate and scale; `translate(2X 0) scale(-1 1)` mirrors one whose middle is at X. A wood is its outline, with `data-tree`; a crystal chain is its middle line, with `data-chain`.
- The page gives a new or pasted item its id (letters, digits, `. _ - :`), one that no item, removed item or label has. The save refuses one of drawing.svg, and one that the change makes double, also inside a `g`: a copy of a `g` needs new ids for its parts. A file that had such before can still be saved.
- `area: null` on a new item: the save puts it in the area of the drawing whose pieces are nearest, or in a later one when it lies on something there. The order counts within an area. The areas are drawn in the order of the file, so to bring an item before one of another area, give it that one's `area` and place it next to it in `items`.
- A removed item goes from `items` to `removed`; an item that is in neither counts as removed, so none is lost. One that was never saved can just go. One that was saved but never committed leaves the file when it is removed.
- A removed item has `after`, its old place: the id of the item that stands directly before it in its area, removed or not, or null for the first of the area. The page sets it too when it removes one. To bring an item back the page puts it after that one, or, while that one is removed as well, after what the chain of `after` leads to, and takes the key off. The save does not need it and never writes it.
- The page lays the items as compose does: stencils of `woods.standing` (tokens.json) over all others, the one whose foot is lower on the map in front, and ships over those. Their place in `items` does not show, so they have no buttons for the order.
