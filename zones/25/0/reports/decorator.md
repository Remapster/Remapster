# Decorator, map 25/0, r0

## This round

The regeneration ticket asks for the water names at the places of `water-names.json`, with the sea drawn on under them to the edge of the map.

- **Sea of Zafmlug** and **Cascade Edellaine** stand exactly at the given places, with the given line breaks.
- **Rafeloux River** is on two lines as given, but 6 px west and 21 px north of its place: the river bank ran through its lower corner there.
- The three labels took over the ids of `water-names.json`.
- **The sea** needed no change: it was already drawn to the edge of the map and follows the coast in this drawing point for point. In the preview it has colour under the whole name and past it.
- Nothing else in `decor.svg` or the exit labels changed. There were no findings and no feedback to answer.

## The whole map


- **Water**: the sea along the cartographer's coast, out to the edge of the map, with the big islet and two small ones left open; the Cascade Edellaine pool and the Rafeloux River between their banks, in the one water colour.
- **Landmarks**: the brown ravine at J-9 as a flat fill, the broken rope bridge over it, the lookout on the beach at L-12, and a waterfall stencil at the Cascade Edellaine (seen in 3D).
- **Decorations**: mountains and hills where the game map draws its ranges, moved a little to stay clear of floor, walls, water and labels; conifers on the valley floors where it draws trees.
- **Labels**: Cascade Edellaine, Rafeloux River, Sea of Zafmlug and the four exits. The exit arrows start where the drawn roads end.

## Unsure

- The label check still names Sea of Zafmlug, since the empty corner of its box lies over the shore. The letters are clear of it. It is in the handoff as meant.
- The last run had moved the sea's name clear of the compass. The preview shows no compass, so I could not see whether it finds room beside the name's new place.
- The sea north of (586,396) and south of (1634,1853) has no shore in the data; it ends there in the fade, without a line.
- The game map shows no sea at all north of about y 995. The coast in the data goes on, so the sea follows it.
- Trees are thinner than on the game map, above all in I-11 to K-11 and at H-8: at stencil size they covered each other and the ledges. A few hills had no free place either. The range south of the Sacrarium label (H-4) is hills, since a mountain does not fit between the two labels.
- `decor-check` names the ravine fill and the bridge on the ravine's outline. Both are meant.
- I drew no stairs: I saw none in the crops I looked at, but did not search every slope. I drew no one-way arrows at the ledges, since I did not check which drops people can jump down.
