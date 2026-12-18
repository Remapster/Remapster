# The label format

An entry of `out/labels.json`. All positions and lengths are px of the 2048 px map, x east, y south.

| field | meaning |
|---|---|
| `id` | a short id, used once |
| `type` | `place`, `building`, `region`, `door`, `water_name`, `relief_name`, `callout` or `note` |
| `anchor` | `{"map": [x, y]}`: the point the label names |
| `label` | `text`; `sub` and `pre` (a smaller line below or above); `offset` [dx, dy] from the anchor; `align` left, center or right; `valign`; `rotate` (degrees clockwise); `wrap` (the widest a line may be) |
| `leader` | optional: the line from the anchor to the label, which ends on floor when drawn: `points` (its bends, relative to the anchor), `shape` straight, elbow or curve, `attach` (the side of the text it ends at), `start` none, dot, square, ring or arrow |
| `style` | only to change the type's own style |
| `note` | required: where the name comes from, starting with the source |
| `room` | the sub-area id, for a label anchored in a room |

A name with capitals is written with capitals in `text`.
