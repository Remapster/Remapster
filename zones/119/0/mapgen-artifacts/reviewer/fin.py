import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the data and the game map closely: outline, rock islands, exits, road, names and both bones are there and at their places, and every exit can be reached. What disturbs is Drogaroga's Spine: two ledges run doubled along its upper edge, a shadow lies on the high side of it, and one short road bank pokes out from under it."
d['new']=[
{"role":"cartographer","cell":"E-7/c4","box":[628,934,768,954],"ids":["ledge-tea00a","ledge-t27b09"],"severity":"medium","category":"readability",
"title":"Two ledges run doubled along the upper edge of Drogaroga's Spine",
"text":"ledge-tea00a (x 630 to 750) and ledge-t27b09 (x 1103 to 1256, y 1002 to 1012) lie 0 to 4 px from the upper outline of the bone. The two lines merge and part again, so the outline reads as one thick, blotted line with slivers of floor in it, and neither the bone nor the cliff can be made out. The cliffs are real, but they lie in part under the bone. Right: let these two stretches run under the bone, about 4 to 6 px farther south between its two outlines (about y 943 to 946 in the west, about y 1008 to 1010 in the east), so that the landmark covers them. Keep the parts that leave the bone to the south, at x 592 to 622 and from (1267, 1012) on, and keep the upper end of ledge-t4c735 joined to ledge-t27b09. The bone itself stays as it is. Also in: F-7, I-8, J-8."},
{"role":"compose","cell":"I-8/b2","box":[1110,980,1210,1004],"ids":["ledge-t27b09"],"severity":"medium","category":"correctness",
"title":"The shadow of ledge-t27b09 lies on the high ground north of it",
"text":"A dark patch lies on the open ground north of the Spine, x 1115 to 1205, y 980 to 1003. The land trim has the ground there at about 5 to 10 yalms and the ground south of the ledge at about -5 to 0, so the north side is the high one and a shadow there makes it look like the foot of a cliff (H-06). The cause seems to be the height of the bone, 35 to 45 yalms in the spine trim, taken for the high side of the ledge. Right: the shadow follows the ground of the land trim and falls to the south, and the ground north of the ledge has no patch."},
{"role":"cartographer","cell":"F-8/d1","box":[813,951,825,983],"ids":["ledge-6"],"severity":"low","category":"readability",
"title":"Two short ends of ledge-6 poke out from under the Spine",
"text":"The road bank ledge-6 (x 819, y 955 to 979) is crossed by the bone, so only a stub of about 4 px shows above it and one of about 12 px below it. They look like a stray stroke through the bone and explain no bank. Right: leave ledge-6 out; the road shows the way under the bone by itself. Also in: F-7."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 119/0, Meriphataud Mountains

All 75 cells were looked at. The map is close to finished. There are three findings, all at Drogaroga's Spine: two ledges doubled along its edge (cartographer, medium), a shadow on the wrong side of one of them (compose, medium), and a short road bank that pokes out from under it (cartographer, low).

## Unsure

- **Moving the two ledges under the bone** takes them 4 to 6 px from where the data has the cliffs. I hold a clear landmark for worth more there; an editor may see it otherwise.
- **The shadow** may change when the two ledges move. Its cause, the height of the bone, is my reading of the two height maps, not checked in compose.
- **The top of the Spine** counts as floor in the data (x 1116 to 1440). The map shows no way up, as the game map does. Whether players get there was not checked in the game.
- **The Outpost's leader** is flagged for crossing two lines. It crosses the outer wall and the road, which has no outline, and the game map draws it the same way, so it is no finding.

## Checks that say NOT OK, and why that is fine

- reach: the "closed way" at (610, 940) is the inside of the bone. All four exits can be reached.
- lint: the loose ends are canyon steps and road banks that end where people walk round them.
- drops: I read only the tallest of the list. Those are the sides of the Spine, whose outline is the decorator's. For the rest I went by the height maps, cell by cell.
- decor-check: the road lies along its own banks, which is meant; the Spine's lines are in the findings.
""")
