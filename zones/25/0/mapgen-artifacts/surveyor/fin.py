import json
s=open('out/trim.json').read()
for a,b in [("at H-9, to the south","at H-10, the way to the south"),
 ("at G-7, to the door _0p2","at G-7, by the swirling vortex"),
 ("at K-10\"","at K-10, to Tavnazian Safehold\""),
 ("at F-7, to the door _0p3","at F-7, behind the door _0p2")]:
    assert a in s,a; s=s.replace(a,b)
open('out/trim.json','w').write(s)
A=["cartographer","reviewer"]
h=[
 {"id":"high-ground-removed","for":["reviewer","cartographer","decorator"],"text":"The cut takes away high ground more than 3 yalm over the floor beside it, so the hills round the valleys are white in the pictures. It is ground no path reaches. The game map draws mountains there; they are to be drawn as stencils from the game map. White beside the floor is rock, not a gap. Straight edges of the white are the ends of the terrain blocks, not walls.","applies_to":{"box":[110,85,470,460]}},
 {"id":"beach-cliffs-removed","for":A,"text":"The cover lists the high ground round the beach at K-12 and L-12, 4 to 18 yalm high, as crossing from ground to ground. It is the top of the cliffs, not a bridge, and nobody reaches it.","applies_to":{"box":[330,338,393,382]}},
 {"id":"trees-removed","for":["reviewer","decorator"],"text":"The large trees are removed, since their crowns lie over the floor. The game map draws trees on the valley floors: take their places from it.","applies_to":{"box":[160,115,390,385]}},
 {"id":"ravine-j9","for":["cartographer","reviewer","decorator"],"text":"The ground the game map hatches in brown is a deep wooded ravine, its bottom at about -24 yalm, with a broken rope bridge over it. The data has no walkable floor in it or on the bridge. The trim keeps both, without the trees.","applies_to":{"box":[290,265,326,286]}},
 {"id":"tunnels","for":A,"text":"These ways run under rock, which the trim removes: H-10 to the south, F-7 behind door _0p2, G-7 by the swirling vortex, G-4 to Sacrarium, K-8 and K-10 to Tavnazian Safehold, I-11 behind door _0p0, and those behind doors _0p1 and _0p3. At six mouths the top of the rock arch, about 4 square map units each, counts as walkable too; it is removed so that the way below reads as one."},
 {"id":"west-pieces","for":A,"text":"Two pieces of floor on the west coast stand apart from the rest: one behind door _0p3 and one behind door _0p1. Each is open ground with a tunnel to its door. The game map draws neither.","applies_to":{"box":[121,189,233,350]}},
 {"id":"huts","for":A,"text":"Small wooden huts at E-7 (map units 169, 234) and J-11 (320, 337) have floor and a door each. Their roofs are cut away."},
 {"id":"lookout","for":A,"text":"The brown wooden thing on the beach at L-12 is a lookout with a platform; it covers about 2 square map units of ground below.","applies_to":{"box":[380,367,385,371]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 25/0, Misareaux Coast, round r0

One trim, `field`. All the floor is one level, and hardly any lies over other floor.
The cover passes: 99.87% of the reached floor shows (94.6% with nothing removed).

## What is removed

- The large trees: their crowns hide ground people walk on.
- Everything more than 3 yalm over the floor: the rock over the tunnels, the roofs of two huts, high ground beside the floor.
- The rock arch at six tunnel mouths, by a cut at a fixed height. The top of each arch counts as walkable, so the general cut left it standing over the way below.

## Tried and not taken

Trees removed and cuts only over the tunnels: this keeps the hills in the picture (99.34%), but gives 626 wall lines, many on far hills, and broken lines along some valley edges. The chosen trim gives 394, with more of those edges whole.

## Remarks and findings

None this round.

## Unsure

- The hills nobody reaches are missing from the pictures, about 2100 square map units of ground that could be stood on. The game map shows mountains there. If the later roles need the terrain, the other version is the way back.
- Much of the reached floor is higher ground round the valleys, which the game map does not draw as floor. I left it in, because the data says people reach it; I did not check this in the game.
- The tops of the six arches, about 4 square map units each, show in no trim.
- The preview has broken lines along many valley slopes. I left the tracing settings at their defaults and tried no others.
""")
