# Decorator, map 238/1, round r0

A run for a regeneration ticket. No open findings; two remarks, both already done in the files of the last run. Checked again: every label against the numbers in the remark by script, then the whole map in a new preview beside the game map. Nothing in decor.svg or labels.json was changed.

- pond-green-water: done. The Blacktea River (water.blacktea) is now rm-f-pond, like the two ponds; rm-f-water is used nowhere. Shapes and edges are as they were.
- labels-as-before: done. All 13 labels, their leaders and the exit arrows have the positions, types and wraps of the remark, with today's ids. The second arrow to the south (south.arrow) stays. Every leader's dot stands inside its gold building, clear of its lines. water-names.json was not used, as the remark goes before it.

Kept from earlier runs:
- F001: the West Sarutabaruta arrow starts north of the road's end and crosses nothing.
- F003: the Odin's Gate road has a wall on both sides.
- F004: no line runs through the Ensasa's Catalyst Shop label.
- F006: the south road and the arrow below it are there.
- F011: the circle in Huntsman's Court is there. The name now lies over it, as labels-as-before asks.

Unsure of:
- Huntsman's Court: the tip of the apostrophe touches the lower edge of Optistery's east half. I kept the given place; 3 px down would clear it.
- Odin's Gate: the tops of the tallest letters come right up to the grid line y 576. Kept as given.
- `svgq.py labels` still names three labels (Odin's Gate, Huntsman's Court, Blacktea River), all for the given places. `decor-check` names the two huts of the residential gate, which stand across the wall as on the game map.
- The last 80 px of the Blacktea River follow the game map, not the data.
