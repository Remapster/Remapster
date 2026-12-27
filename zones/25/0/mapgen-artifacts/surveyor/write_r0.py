import json
p = 'out/handoff.json'
h = json.load(open(p, encoding='utf-8'))
new = [
 {"id": "sea-bed-under-cliffs", "for": ["cartographer", "decorator", "reviewer"],
  "applies_to": {"box": [305, 366, 402, 405]},
  "text": "The cut bares the sea bed under high cliffs at four places round the beach and the south headland, so the picture shows dark water there, and the preview has wall lines round some of it. It is land, no sea: map units (352, 368) to (360, 381), (385, 368) to (400, 382), (320, 384) to (333, 397) and (309, 400) to (316, 403). With nothing removed, cliff tops 0 to 16 yalm high cover them. The shore is the foot of the cliffs south of them, as the finished map has it."},
 {"id": "sea-surface-data", "for": ["cartographer", "decorator", "reviewer"],
  "applies_to": {"box": [0, 85, 512, 512]},
  "text": "The data has a sea bed only in the south-east, from about (288, 368) to (429, 448) in map units. Its straight ends, and the white gap in it at (352, 432) to (384, 448), are ends of the data, not shores: the sea goes on past them. West and south-west of the coast the data has nothing but rocks in the sea, the largest the islet at (90, 336), which the game map draws too."},
 {"id": "sky-rocks-removed", "for": ["reviewer", "cartographer", "decorator"],
  "applies_to": {"box": [10, 150, 100, 258]},
  "text": "The cut removes a group of rocks, trees and strips of ground that stand in the untrimmed picture west of the coast. Those probed hang 83 to 342 yalm up in the sky. The game map draws none of them, and there is open sea or paper below, no islands."},
]
ids = {n["id"] for n in new}
h = [x for x in h if x["id"] not in ids] + new
json.dump(h, open(p, 'w', encoding='utf-8', newline='\n'), indent=1, ensure_ascii=False)

open('out/report.md', 'w', encoding='utf-8', newline='\n').write("""# Survey of 25/0, Misareaux Coast, round r0 of the regeneration

`trim.json` is unchanged: one trim, `field`. The ticket is about names on water and how far the sea is drawn, which are not decided by the trim. I checked what the trim shows of the sea and added three handoffs.

The cover passes: 99.87% of the reached floor shows. The preview gives 394 wall lines. Both are as in the last run.

## What is removed

- The large trees: their crowns hide ground people walk on.
- Everything more than 3 yalm over the floor: the rock over the tunnels, the roofs of two huts, high ground beside the floor.
- The rock arch at six tunnel mouths, by a cut at a fixed height. The top of each arch counts as walkable, so the general cut left it standing over the way below.

## The sea

- At four places round the beach and the south headland the cut takes away cliffs and bares the sea bed under them. The picture shows water where there is land. I left the trim as it is, since the shore of the finished map is right and a new trim would move the ground under every later role. Handoff `sea-bed-under-cliffs` gives the places.
- The sea bed in the data ends in straight edges in the south-east, and there is none in the west. These are ends of the data, not shores (`sea-surface-data`).
- The rocks and trees west of the coast in the untrimmed picture hang high in the sky, and the cut removes them (`sky-rocks-removed`).

## Remarks and findings

None this round.

## Unsure

- `water-names.json` is not in this folder, so I could not compare its places with the sea in the data.
- I probed four of the pieces in the sky, not each one.
- From the last run, and not looked at again: much of the reached floor is higher ground round the valleys, which the game map does not draw as floor. The data says people reach it; it was not checked in the game.
- The hills nobody reaches are missing from the pictures, about 2100 square map units. The game map shows mountains there.
- The tops of the six arches, about 4 square map units each, show in no trim.
""")
