# Ornament file format

This is the format for the labels and ornaments that sit on top of a generated map: exit labels, callouts, banners, compass, notes. One file per zone map holds the generated ornaments and the hand-made ones side by side. Theme files hold the look.

- Schema: [`ornament.schema.json`](ornament.schema.json) (JSON Schema 2020-12, covers map files and theme files).
- Example: [`examples/151_1.json`](examples/151_1.json) reproduces the ornaments of the hand-drawn Castle Oztroja map 1, with [`examples/theme-default.json`](examples/theme-default.json) and a variant [`examples/theme-shadowreign.json`](examples/theme-shadowreign.json).
- Generator rules: [`ornament-rules.yaml`](ornament-rules.yaml).
- Check files with `uv run --with jsonschema python3 -I tools/ornaments/validate.py <map files> <theme files>`. It runs the schema, then checks what a schema can't: override ids that point at nothing, overrides that break an ornament, duplicate ids and style keys missing from the theme.

The addon reads nothing of this.

**Most maps have no `ornaments.json`.** The labels of every generated map are in its `labels.json`, and `compose` draws those. mapgen writes an `ornaments.json` only for a map that has a `settings.json` or has the file already.

**The title is built another way** (2026-12-24, [mapgen's spec](../mapgen/SPEC.md), section 43). It takes the place of `banner` and `floor_stack` below:

- It is in the map's `title.json`, not in `ornaments.json`. compose, setup and the sandboxes take an `ornaments.json` as the map's whole list of exits, so a file made only for a title would drop the exits setup found, and compose writes that file again with every label.
- Its shape is `assets/ornaments/title.svg`, with the stencils and tokens, not a symbol in the addon's folder.
- There is one scroll. The map line is lettering under it, so `banner.subtitle` has no ribbon of its own.
- Scroll, map line and levels are one group with one place, so `floor_stack.anchor` is not needed. A map's level is in its zone's `zone.json`.
- The place is in px of the 2048 px map, as in `labels.json`.

**So is the compass** (mapgen's spec, section 45). It takes the place of `compass` below: its place is in the map's `compass.json`, and its shape is `assets/ornaments/compass.svg`. compose draws the group `compass` of that file as it is. The middle of `ring` is the point that `at` names, and the file's page is the room it takes on the map.

## Decisions

The owner settled three points on 2026-12-14. The rest of this page follows them.

- **File layout.** One ornament file per zone map, with three sections: `generated`, `manual` and `overrides`. The files live with the map, as `zones/<zone>/<id>/ornaments.json` (until 2026-12-22 `metadata/ornaments/<map>.json`). There is no second file per map.
- **Data sources.** The generator aims to need nothing from LandSandBoat or GordianXI. It reads the owner's own client data with Remapster's own code, plus live captures from the game. When that is not enough yet, fallback 1 is running or porting their tools, and fallback 2 is reading their data at build time without publishing anything derived from it. [`ornament-rules.yaml`](ornament-rules.yaml) lists the sources of every rule in that order, says which rules need a fallback today, and what would remove it.
- **Exit labels replace the zone marker.** On generated maps the exit label is the click target for a zone line and the runtime does not draw the `zone` marker icon for it. See [Exits and the zone marker](#exits-and-the-zone-marker).

## Where the files live

Only the first row exists. The other three, and what this page says that the runtime does, were a plan for the first addon.

| file | owner | content |
|---|---|---|
| `zones/<zone>/<id>/ornaments.json` | generator and people | one zone map: `generated`, `manual`, `overrides` |
| `addons/remapster/metadata/ornaments/themes/<id>.json` | artist | palette, fonts, symbols, styles |
| `addons/remapster/metadata/ornaments/strings/<lang>.json` | generator and translators | string table for text keys |
| `addons/remapster/img/ornaments/symbols/*.svg` | artist | compass, banner ribbon, crests, stamps, arrows |

`<id>` is the number the game gives the map. `map` in the file is the Remapster map number: the 1-based index into `zones/<zone>/first-addon.json` `maps[]`, or `null` for a map that the first addon did not have. `map_id` is the client's map record id, which can differ (Oztroja map 1 is map_id 1, but its map_id 15 is Remapster map 7).

## Map file

```jsonc
{
  "format": "remapster-ornaments/1",
  "zone": 151, "map": 1, "map_id": 1,
  "projection": { "scale": 2, "off_x": -288, "off_y": -256 },   // copied from the client map record
  "theme": "default",
  "generator": { "tool": "...", "rules": "docs/ornaments/ornament-rules.yaml@<sha>", "date": "...", "orphans": [] },
  "generated": [ /* owned by the generator */ ],
  "manual":    [ /* owned by people */ ],
  "overrides": { "<generated id>": { /* merge patch */ } }
}
```

### Who owns what

The generator rewrites `generated` from scratch on every run and never touches `manual` or `overrides`. People never edit `generated`. To change a generated ornament, add an entry to `overrides`, keyed by its id. The renderer draws `generated` with `overrides` applied, then `manual`.

An override is a JSON merge patch (RFC 7386): objects merge key by key, arrays and plain values replace, `null` deletes a key.

```jsonc
"overrides": {
  "exit.zone_line:z470": { "label": { "offset": [-86.3, -8.0], "align": "center" } },     // move
  "furniture.banner:map": { "subtitle": { "key": "map.subtitle.named",                     // retext
                            "args": { "n": 1, "name": { "en": "First Floor" } } } },
  "door.named:_4a1": { "hidden": true },                                                    // hide
  "exit.zone_line:z472": { "style": "label.exit.field" }                                    // restyle
}
```

Overrides survive regeneration because generated ids are stable: `<rule id>:<data key>`, where the data key comes from the client data, not from list order. A zone line is keyed by its RID box id (`exit.zone_line:z470`), a floor seam by the two mapIds and a run index (`floor_link.seam:1-2#0`), an entity by its entity id. When a run no longer produces an id that has an override, the generator keeps the override and lists the id in `generator.orphans`, so a person can delete or re-key it. Nothing is lost silently. A label that the decorator placed has the id `agent:<name>`. Its rule, `mapgen.agent`, is not in the rules file.

**Exit labels placed on a generated map.** On a map mapgen made, the decorator places the exit labels in `zones/<zone>/<id>/labels.json`, and `compose` draws those in `map.svg`. Where a map has an `ornaments.json`, that still has the generator's entry for each exit. A reader of `ornaments.json` applies `labels.json` by id: an entry there (px of the 2048 map when the file says `"units": "px"`, else map units) replaces the `generated` entry with the same id.

Manual ornaments use ids starting with `m:`.

Options I considered and did not pick:

- Inline overrides inside each generated ornament. The generator would have to merge on every run, and a bug there loses hand edits. A separate `overrides` map keeps the generator's job to "replace one array".
- Matching overrides by position ("the exit label nearest 191, 264"). Fragile when the generator moves things; ids from the data are better.

### Coordinates

Anything with a game position is anchored in world coordinates, Windower axes: `{"world": {"x": east, "y": north, "z": height}}`. `z` is optional and only needed where a map holds several height layers. The map record turns it into map units:

```
px = scale/5 * x - off_x        py = -scale/5 * y - off_y        (0..512; x4 for the 2048 art)
```

Map furniture (banner, compass, floor stack, legend, nation header) has no game position and uses `{"map": [x, y]}` in map units.

Everything relative to an anchor (label offsets, leader bends, arrows) is in map units, so text keeps its size and distance from the anchor at any render size. A 2048 PNG, a 512 DAT texture and an SVG at any zoom use the same file.

Map units are the 512 space of the client's map records and of the SVG `viewBox` the proof of concept writes. Remapster's marker metadata uses 2048 space; divide by 4.

### Ornament fields

Every ornament has `id`, `type` and `source`. The rest depends on the type.

| field | meaning |
|---|---|
| `source` | generated: `{kind: "generated", rule, key, confidence}`. manual: `{kind: "manual", author, from, note}` |
| `anchor` | `{world: {x, y, z?}}` or `{map: [x, y]}` |
| `label` | `text`, `sub` (smaller line below), `pre` (smaller line above), `offset` [dx, dy] from the anchor, `align` left/center/right, `valign`, `rotate` (degrees clockwise), `wrap` (width in map units), `path` (text along a polyline, for rivers) |
| `look` | how this one label differs from its style: `size` (a share of the style's, 0.3 to 4), `opacity` of the letters (0 to 1), `glow` (a share of the style's, 0 to 3) |
| `leader` | line from the anchor to the label: `points` (bends, relative to the anchor), `shape` straight/elbow/curve, `attach` (side of the text block), `start` none/dot/square/ring/arrow |
| `arrow` | free arrow beside an exit label: `from`/`to`, or `angle` + `length` + `gap`; `count` for parallel arrows |
| `glyph` | `{symbol, rotate, scale}`, a theme symbol (one-way arrow, pictogram, the arrow in "↓ Ramp B") |
| `style` | theme style key; default per type from the theme's `defaults` |
| `layer` | toggle layer; default from the style |
| `min_zoom`, `max_zoom` | visible zoom range, in Remapster zoom (texture width / 2048) |
| `priority` | 0-100. When labels collide, the lower priority hides first |
| `collide` | `false` = never hidden by decluttering (furniture, exits) |
| `hidden` | hide without deleting (mostly used in overrides) |
| `link` | `{zone, map}` destination of exits and floor links. The label is clickable like a transition marker. Required on zone-line exits (see below) |
| `comment` | free text for people |

Type-specific parts:

| type | parts |
|---|---|
| `parchment` | `texture`, `seed` |
| `edge` | `edge` torn/clean, `seed` |
| `grid` | `cell`, `origin`, `cols`, `rows` (defaults 32, 16, 15, 15) |
| `banner` | `anchor`, `title`, `subtitle`, `width` |
| `floor_stack` | `anchor`, `levels`, `current` (0 = bottom) |
| `compass` | `anchor`, `size`, `glyph` |
| `nation_header` | `anchor`, `pre`, `title`, `crest` |
| `legend` | `anchor`, `entries[{symbol, text, sub}]` |
| `backdrop`, `context` | `asset` + `rect`, or `geometry {zone, map_id, mode}` to ghost another floor from the collision data, `opacity` |
| `exit`, `floor_link`, `callout`, `door`, `building`, `place`, `region`, `water_name`, `sea`, `relief_name` | `anchor`, `label`, `look`, `leader`, `arrow`, `glyph` |
| `passage_stub` | `anchor`, `angle`, `length` |
| `one_way`, `pictogram` | `anchor`, `glyph` |
| `terrain_stamp` | `glyph`, and `anchors[]` or `scatter {terrain, density, seed}` |
| `note` | `anchor`, `label`, `leader`, `target` |
| `route` | `path[]` (world points), `label`, `arrows` |

The schema enforces these lists: an exit with a `levels` key, or a banner with a `leader`, fails validation.

### Text and languages

`text`, `sub`, `pre`, `title` and `subtitle` take one of three forms:

```jsonc
"Password #1"                                          // English literal
{ "en": "Password #1", "ja": "合言葉 #1" }               // literal per language
{ "key": "zone.name", "args": { "zone": 119 } }        // string table lookup
```

Keys resolve through `strings/<lang>.json`, which the generator fills from the client for anything the client names: `zone.name` reads the zone name table (d_msg 55465 in the English client, the same row in the Japanese one), so exit labels and banner titles come out in either language with no hand work. Fixed phrases are keys too, so a translation is one file:

```jsonc
// strings/en.json
{ "map.subtitle": "Map #{n}", "map.subtitle.named": "Map #{n} - {name}", "map.link": "Map #{n}",
  "map.link.sub": "(Map #{n})", "exit.residential": "Residential Area", "legend.entrances": "{zone} Entrances",
  "callout.route_to": "Sea Route to", "floor_link.elevator": "Elevator" }
```

An argument can itself be text (`"name": {"en": "First Floor"}`), which is how a manual floor name sits inside a generated subtitle.

Upper case and letter spacing are style, not text: the banner stores "Castle Oztroja" and the style makes it CASTLE OZTROJA. This keeps the string table usable for both.

## Theme file

```jsonc
{
  "format": "remapster-ornament-theme/1",
  "id": "default",
  "palette": { "ink": "#6e4523", "ink_light": "#977a54", "exit_field": "#9c4c36", "residential": "#5d5477" },
  "fonts":   { "serif": { "family": "Constantia", "fallback": ["Georgia", "serif"] } },
  "symbols": { "compass": { "href": "symbols/compass.svg", "size": [95, 125], "anchor": [47.5, 62.5] } },
  "defaults": { "exit": "label.exit", "callout": "callout" },
  "styles": {
    "label.exit":       { "text": { "font": "serif", "size": 10.5, "fill": "@ink" },
                          "arrow": { "colour": "@ink_light", "width": 0.5 }, "layer": "exits", "collide": false },
    "label.exit.field": { "extends": "label.exit", "text": { "fill": "@exit_field" }, "arrow": { "colour": "@exit_field" } },
    "callout.password": { "extends": "callout" }
  }
}
```

- `palette` names colours; styles refer to them as `@name`. A theme variant changes the palette and every style follows.
- `extends` works on themes (shadowreign extends default and swaps the paper and ink) and on styles (`label.exit.field` extends `label.exit`).
- A style holds one block per part: `text`, `sub`, `pre` (font, size in map units, weight, italic, case, letter spacing, line height, fill, halo, opacity), `leader`, `arrow`, `stroke` (colour, width, dash, arrow head), `dot` (shape, size, fill), and defaults for `layer`, `min_zoom`, `priority`, `collide`, `symbol`.
- A map picks its theme with `theme`. The default is the zone's existing margin style (`zones/<zone>/first-addon.json` `style`: abyssea, dynamis, escha, shadowreign, woe), so themed parchment and themed runtime margins stay in step.

The style keys in [`examples/theme-default.json`](examples/theme-default.json) cover every type in the survey. The naming is `<family>.<variant>`: `label.exit`, `label.exit.field`, `label.exit.residential`, `callout.password`, `callout.building`, `label.water.sea`, `note.handwritten`. Spalose can restyle all password callouts by editing `callout.password` once.

Font sizes and colours in the example theme are measured off the art (OCR box heights and ink colour) and rounded. The font families are placeholders apart from Constantia, which the runtime theme already uses; see the open questions in the survey.

## Declutter and zoom

Remapster zooms from 0.2 to 5. The art is drawn for about 1:1 at 2048. Proposed defaults:

- Furniture, exits and stubs: `collide: false`, always drawn.
- Everything else: drawn in `priority` order; a label whose box overlaps an already placed one hides. Callouts 60, floor links 70, place names 45, doors 40, regions 30, water and relief 20-25, notes 10.
- `min_zoom` per style lets small text (doors, sublabels) drop out at low zoom instead of turning into noise.

For the static PNG and DAT exports, the renderer can skip decluttering and draw everything that is not hidden, like the art does today.

## Exits and the zone marker

Decided by the owner on 2026-12-14: on a generated map the exit label is the click target and replaces the runtime `zone` marker icon. Never draw both.

- Every exit from `exit.zone_line` carries `link`. `validate.py` fails a zone-line exit without one, also after overrides.
- The runtime hides a `zone` transition marker when an exit ornament on the same map links to the same zone (and the same map, when both name one) and its anchor is within 80 map units of the marker. Exit labels sit a median 48 units from the hand-placed marker, p90 71.
- Clicking or hovering the label does what the marker did: the same tooltip ("→ zone - floor") and the same action.
- A `zone` marker that no exit ornament matches keeps its icon. A zone line the generator missed, or one hidden by an override, stays clickable that way.
- A manual exit that names a zone should carry `link` too, so it takes over the icon the same way.
- Other markers are unchanged: `residential`, `map_*`, `drop_*`, `land_*` and `teleporter_*` keep their icons. Floor-link labels stay hidden where a `map_*` marker exists.

## Layers

`layer` groups ornaments for Remapster's toggle column: `furniture`, `exits`, `callouts`, `labels`, `terrain`, `notes`, `routes`. These are new layer names; the toggle buttons need images in `addons/remapster/metadata/ui/layers` before they show (the addon hides toggles without metadata).

## What this does not cover

- The map geometry itself (floor fill, walls, water, building fills, terrain colours). That is the SVG generator's job; ornaments draw on top.
- Runtime markers (`zones/<zone>/first-addon.json` markers, `addons/remapster/metadata/markers`). Ornaments complement them. The rules file says, per type, what the runtime already draws and how a rule avoids drawing it twice: zone-line exit labels replace the `zone` icon, floor-link labels are generated hidden where `map_*` markers exist.
