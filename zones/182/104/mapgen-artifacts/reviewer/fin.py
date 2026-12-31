import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clean, readable map: one winding way of five arenas joined by four long flights of stairs, closed all round, as the data has no exit. Every wall joins, every way is open and the broken stairs are shut at their breaks. Two blemishes are left for the decorator, the rim of the basin and the plants of the conflux arena."
c=d['coverage']
c['J-8']+="; the drops listed here are the shrubs, not ledges"
c['E-10']+="; the drops listed here are the shrubs"
c['F-7']="water, fountain and pillar in place; basin.rim covers the outer half of wall-2, which leaves the thin edge S-04 asks for; the walkable rim is filled like bare land (raised)"
c['F-6']+="; the corner fills meet the wall only where they stand on it"
c['G-11']="only the south wall at the top edge, straight and whole; the strip outside it is the broken rim beyond the parapet, rightly left out"
c['J-11']="arc whole, free rock ringed, rock.edge meets the wall on both sides so no gap shows; spires outside the wall; tree and bush stand beside the sand (raised); the drops listed here are plants and rock"
c['G-9']+="; the flat sheets far below have no surface in the pictures and nobody reaches them"
d['new']=[
{"role":"decorator","cell":"F-7","box":[725,833,827,935],"ids":["basin.rim"],"severity":"low","category":"wrong",
 "title":"The rim of the basin looks like land nobody walks on",
 "text":"basin.rim fills the stone rim, 8 to 13 px wide, with the colour of the land outside. The rim is two low steps of 0.4 yalm each (-53.9, -53.5, -53.1 yalm at x 776, y 918 to 928), and both walkable.geojson and reachable.geojson have it as floor right up to the water. Only a gold building hides floor (L-01, F-02). Right: the floor shows on the rim, with basin.rim-edge kept as its outline; the water, wall-2 and the fountain stay as they are. If wall-2 then looks too heavy for a basin's edge, tell the cartographer."},
{"role":"decorator","cell":"J-11","box":[1210,1334,1275,1401],"ids":["tree.conflux","bush.conflux"],"severity":"low","category":"correctness",
 "title":"Tree and bush of the conflux arena stand beside their sand",
 "text":"The foot of tree.conflux is at about (1230, 1381) and bush.conflux lies at about (1260, 1390), both on the paving. The sand, floor-6, ends at y 1382 and begins at about x 1244 there. In the texture map the shrubs grow at about (1243, 1360), (1258, 1370) and (1242, 1380), on the sand and at its edge. On the other patches the plants stand on their sand. Right: the bush on the sand at about (1256, 1370), and the tree with its foot on or at the edge of the sand, both clear of the wall and of rock.edge; if there is no room for both, the bush alone is enough."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 182/104, Walk of Echoes

The map is clean: 46 cells looked at, two findings, both low, both for the decorator.

## Routes

The map has no exit and no passage, so the walk starts at the conflux and goes up the one way there is.

- Conflux arena to west arena, by J-11, I-10, H-10, G-10, F-10: open all along, stairs readable. Raised: tree and bush beside their sand (J-11). Cleared up: the rock on the edge meets the wall on both sides, no gap.
- West arena to garden arena, by F-10, G-9, H-9, I-9, J-9: open; the dip in the north wall at F-9 is the broken parapet and reads as closed.
- Garden arena to fountain arena, by J-8, I-7, H-7, G-7, F-7: open; the sand reads as planted ground, not as a hole. Raised: the rim of the basin is floor but looks like bare land (F-7).
- Fountain arena to top arena, by F-7, G-6, H-6, I-6, J-6: open, stairs readable.
- The five broken stairs (E-5, E-8, H-5, K-5, K-9): each ends at an uneven closing line. The data has no exit there and an unseen wall at two of them (E-8, H-5), so closed is right.
- No game map to lay beside this one.

## Unsure

- The rim of the basin: the data says people walk on it; nobody has tried it in the game.
- The free rock at J-11: the floor data runs under it. The 3D view shows solid rock from the floor up, so the ring stays.
- The scenery platforms in the void (north, west of the top arena, south of the fountain arena) are left out, as the data has no floor there (F-04). Whether they should be shown pale is for an editor.
- drops lists 61 places beside walked floor. I checked them by their positions, not one by one: they lie on the shrubs and rocks of the sand patches. No ledge was found among them.
""")
