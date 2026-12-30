# The label format

`out/labels.json` is `{"units": "px", "labels": [...]}`. An entry:

```json
{"id": "shop.gems", "type": "building", "room": 459, "anchor": {"map": [1032, 1220]},
 "label": {"text": "Gems by Kshama", "offset": [96, -24], "align": "left"},
 "leader": {"points": [[48, 0]], "shape": "elbow", "start": "dot"},
 "note": "gamemap: printed at (1124, 1200)"}
```

| field | meaning |
|---|---|
| `id` | short, used once |
| `type` | see below |
| `anchor` | `{"map": [x, y]}`: the point it names |
| `label` | `text`, with capitals as the name has them; `pre` and `sub`, a smaller line above or below, not on an exit, where compose writes the number of a map itself (E-04); `offset` from the anchor; `align` left, center or right; `valign`; `rotate`, degrees clockwise; `wrap`, the widest a line may be |
| `leader` | optional: `points`, its bends from the anchor; `shape` straight, elbow or curve; `attach`, the side of the text it meets; `start` none, dot, square, ring or arrow |
| `style` | only to differ from the type |
| `note` | where the text comes from, the source first |
| `room` | the room's id, for a label on a room |
| `link` | on exits: the zone it leads to. Keep it |
| `by_hand` | an editor placed this label: leave it as it is. Never set it yourself |
| `look` | an editor's too: `size`, `opacity` and `glow` where they differ from the type's. `glow` beside `labels` is an editor's as well, for all of a kind |

`removed`, beside `labels`, has the labels that an editor took off the map. Leave the list as it is, and give no label the name of one in it.

Types, each with its size: `place` for squares and streets; `building` for shops and buildings; `region` for districts; `door` for named doors; `exit`, where you keep `id`, `link` and style; `water_name` for rivers, lakes, ponds, harbours and docks; `sea` for seas, bays and straits, with a line break after each word (N-14), or as `water-names.json` has them; `relief_name` for hills and cliffs; `callout` and `note` for a short comment on the map. A label that does not fit where the game map prints it may take the next smaller type: `building` or `place` becomes `region`, `region` becomes `door`.
