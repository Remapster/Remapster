import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The regeneration did what it was for: all 19 terrace cliffs are whole, the crystal ridges are chains on thin walls, the shelf has its red arrow, the banner of Jeuno stands clear on the sea, and Map #1 and Map #2 stand clear under their names. One thing is wrong: the leader of the Cavernous Maw's name cuts through a fort, two cliffs and the field's edge. Everything else reads well."
d['remarks']={"cartographer:terrace-cliffs-unbroken":"followed","cartographer:crystal-chain-walls":"followed","decorator:garlaige-shelf-one-way":"followed","decorator:crystal-ridges-as-chains":"followed"}
d['new']=[{"role":"decorator","cell":"K-9/d3","box":[1346,1138,1530,1212],"ids":["teleport.maw_present_left:98"],"severity":"medium","category":"readability",
"title":"The leader of Sauromugue Champaign [S] cuts through a fort and four more lines",
"text":"The leader of the Cavernous Maw's name runs from its dot at (1352,1205) to (1523,1147). After the cliff beside the dot, ledge-tfa472, it crosses the road, ledge-334, the fort wall-27 from side to side, ledge-t458ae and the field's edge wall-10. It looks like a wall or path through the fort, and the eye loses it on the way to the name. By N-11 a leader crosses at most one line besides the edge of its own place, and near a fort it must not look like one of its walls. Move the name to the bare land south-east of the field and keep the dot where it is: in two lines, Sauromugue / Champaign [S], with its left side at about x 1490 between the grid lines y 1344 and 1472. A straight leader from the dot to about (1480,1345) then crosses only ledge-tfa472, the road and wall-16, passes no fort and is about as long as now (190 px). Keep it clear of the red arrow one-way-shelf, which starts just south of the dot: the leader may have to leave the dot a little more to the east first. Another free spot is just as good if its leader crosses no more than that. Also in: L-9."}]
d['changes']=[{"id":"F005","status":"open","why":"Fainter than before, but the straight darker edges at y 640, 768, 832 and 928 can still be seen at zoom 5. It is low and for compose, so for the editors."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 120/0, Sauromugue Champaign (regeneration)

76 of 76 cells seen. One new finding, medium, for the decorator: the leader of Sauromugue Champaign [S] runs through a fort, two cliffs and the field's edge (K-9, L-9). F005 stays open, low and for compose.

What the ticket asked for:

- Map numbers: Map #1 stands under Garlaige Citadel on the sea, 16 px or more from the coast. Map #2 stands under the east name, about 12 px from the coast and 28 px from the way to Meriphataud Mountains. Neither touches anything.
- Banner: The Grand Duchy of Jeuno, name over crest, on the sea above Port Jeuno. `svgq.py banner` says it covers nothing.
- Terrace cliffs: I measured all 19 lines of the remark against the drawing. Each is drawn from end to end, nowhere more than 4 px off.
- Crystal ridges: three chains on their three walls, the gap between the first two open.
- Red arrow: across the cliff at K-9 and K-10, pointing east.

## Routes

- Port Jeuno to the field: D-5, E-6, F-6. Open through the gate of the north rampart.
- Rolanberry Fields to the field: C-8, D-7, E-7, F-7. Open between the two ends of the south rampart.
- West field to the west Garlaige Citadel exit: G-7, H-8, H-9, H-10, H-11. The way goes between the two crystal chains and round the open ends of the cliffs. Clear.
- West field along the road to Meriphataud Mountains: F-6, H-6, I-7, J-7, K-8, K-10, K-11, K-12. No cliff crosses the road.
- East field, terraces and the side cave: K-7, L-8, L-9, L-10. The cave is a dashed covered way with a dead end; the handoff says why.
- East Garlaige Citadel exit to the field: J-11, J-10, K-10, K-9. Down only, over the cliff at the red arrow. This is where the leader is in the way.
- Dead ends: the north bay in F-5 and the valley in G-8 end at rock, as on the game map.

## What I am unsure of

- The Maw's place. The map's list of exits has it at (1352,1205), the markers at (1330,1184). Both were set by hand, 30 px apart. I left the dot where it is.
- The terrace in I-10 east of the south crystal chain. Nobody reaches it, so F-05 would make it bare paper; the remark on the ridge says there is ground on both sides, so I left it as floor. An editor should decide.
- The cliffs follow the height map and the remark. I did not see them tried in the game.
""")
