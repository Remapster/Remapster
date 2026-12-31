import json
h=[{"id":"waves-at-portals","for":["reviewer"],"applies_to":{"box":[840,840,1210,1210]},"text":"By remark portal-waves, nine wave stencils stand across the corridors at their portals, unscaled, their middles at the places the remark gives. Those at I-7, G-8 and I-8 are turned by 90 degrees. The stencils differ in their edges: red, green and blue have dark ones, purple light ones, white brown ones. That is how the stencils are made, not a mistake of this map. The game map draws no portals."},
{"id":"no-names-on-this-map","for":["reviewer"],"applies_to":{"box":[800,820,1230,1596]},"text":"labels.json is empty on purpose. The name Beaucedine Glacier with its arrow, the only name the game map prints here besides the title, went by remark portal-waves, as did the ring of the round hall. The way to the glacier is on map 9/8. The brief's exits here all stay inside the zone and get no name, and by the remark nothing says where a portal leads."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report, map 9/9, decorator, r0

A regeneration ticket, opened by hand, with one remark for the decorator: portal-waves. There are no findings.

## Remark portal-waves: done

- Nine waves stand across the corridors at their portals, on `decorations`, 26 by 20 px, not scaled:
  - North rooms: red (992, 928); purple (1136, 864) and white (1136, 928), both turned.
  - West rooms: purple (864, 912); white (928, 912); blue (928, 1056), turned.
  - East rooms: green (1120, 992), turned; white (1120, 1136); purple (1184, 1136).
- The ring of the round hall is gone, and so is Beaucedine Glacier with its arrow. The map now has no labels.
- No name or mark says where a portal leads.

## Also changed

- `decor.svg`: the empty groups `round-hall` and `southwest-wing` are out, as in the drawing. The style block is that of today's `style/tokens.css`.
- `handoff.json`: the two old entries were about the ring and the glacier's label, and are replaced.

## Looked at

- The preview beside the game map: each wave reaches from wall to wall, and the corridors fade out behind them.
- The checks of labels, leaders and decor report nothing.
- Water, stairs, drops: none on this map, by the brief.

## Unsure of

- The white waves are the faintest on the pale floor at full-map size; only their brown edges set them off. The stencil is used as it is.
- The colours are those of the remark. No picture here shows the portals, so I could not check them.
""")
