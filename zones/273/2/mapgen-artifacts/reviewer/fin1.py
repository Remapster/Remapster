import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"H-9":"drop-east crosses wall-26 from the high to the low side; its border pales wall-26 and the corner of wall-9; crystal unchanged",
"I-9":"the head of drop-east lies on the line of wall-7 at a2, as it is as wide as the way; the chamber is unchanged",
"H-10":"unchanged, the three ways meet openly","I-10":"unchanged, south wall clean"})
d['summary']="The three one-way drops now have their red arrows, each across the right edge and pointing down. The rest of the cave is unchanged and clean. What is left is the size of the arrow, which is too large for ways this narrow; that is for the editors."
d['changes']=[{"id":"F001","status":"fixed","why":"drop-north, drop-west and drop-east cross wall-24, wall-25 and wall-26, with the tail on the high side and the head on the low side; the three lines stay. The tight fit comes from the fixed size of the stencil and is a finding of its own, for the editors."}]
d['new']=[{"role":"compose","cell":"H-9/d2","box":[1070,1125,1100,1160],"ids":["drop-north","drop-west","drop-east"],"severity":"low","category":"design",
"title":"The one-way arrow is too large for narrow ways",
"text":"The head of drop-east is as wide as the way and lies on the line of wall-7, though E-09 asks for room round it. Its light border also pales the walls beside it, most of all the ledge wall-26 that it is there to explain. Also in: G-9 (drop-west, beside wall-25 and wall-14), H-8 (drop-north, beside wall-24), I-8 and I-9 (drop-east). The decorator cannot mend this: the stencil is 112 px long and has one size, and the ways are about 21 px wide. For the editors to decide: may the arrow be smaller in narrow ways? The decorator's handoff one-way-size reckons that 60 % leaves about 3 px free on both sides of each head. Right would also be a border that lightens floor only and leaves wall lines at full strength, as the halo of the other symbols does (L-06)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1 of 273/2, Woh Gates

F001 is fixed: the three one-way drops have their red arrows. One new finding, low, for the editors: the arrow is too large for these ways. Nothing is open for a role. All 17 cells of this review were looked at.

## For the editors to decide

- **A smaller arrow in narrow ways?** The stencil is 112 px long, and its head is as wide as these tunnels, about 21 px. At wall-7 the head lies on the wall's line. The decorator suggests 60 % of the size. Its light border also pales the wall lines beside it.

## What I am unsure of

- **Can people really drop at the three ledges?** The decorator and I both see open edges in the 3D view, about 10 yalm high. That does not show whether the game stops a player there. If it does, drop-north, drop-west and drop-east have to go again. A try in the game would settle it.
- **The two rock bridges** (G-8 and I-8) have open edges too, about 8 yalm up. They have no arrows, and I did not ask for any.
""")
