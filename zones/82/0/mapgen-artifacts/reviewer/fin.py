import json

new=[
{"role":"decorator","cell":"H-7/d2","box":[1070,884,1086,902],"ids":["wall-50","wall-51"],"severity":"high","category":"missing",
"title":"The locked gate at H-7 (_2a3) shows as an open gap",
"text":"Door _2a3 at (1082, 892) stands shut between the blocks wall-50 and wall-51, and decor.svg has nothing there, so the way looks open. A player would go wrong: the palisade wall-66 (G-6) and wall-65 (I-7) let people go north only, so this gate is the way from the East Ronfaure [S] side south to the middle of the forest. The regeneration ticket says that it asks for the key item Sliced Pole. mg view from (1062, 899), yaw 70, shows the lower grille shut in the opening. Right is R-03 for a locked gate, on decorations: two closed rm-f-ink shapes 1.5 px thick, 2.5 px apart (the opening is about 11 px, under 12), straight across from the end of wall-50, line (1072, 889) to (1079, 886), to the end of wall-51, line (1076, 900) to (1083, 896), parallel to the slanted gate and about halfway along the blocks, so that the blocks run on past it on both sides. Fill the space between the two lines with rm-f-gate_locked up to the inner edges of the blocks. The blocks, the opening in the walls and the floor stay as they are."},
{"role":"decorator","cell":"G-6/a1","box":[832,698,844,710],"ids":["wall-44","wall-45","wall-46","wall-47","wall-48","wall-49","wall-52","wall-53","wall-54","wall-55","wall-56","wall-57"],"severity":"medium","category":"missing",
"title":"Six more shut gates show as open gaps",
"text":"Six gates stand shut across the way, and decor.svg has nothing in their openings, so each looks like a free way between two blocks. mg view shows a grille across each one. Right is R-03 for a gate that opens when examined, on decorations: two closed rm-f-ink shapes 1.5 px thick, 2.5 px apart (every opening is under 12 px), straight across from block to block, about halfway along the blocks so that these run on past it, and nothing between the lines. The places, by the middle lines of the blocks: _2a0 G-6, upright lines between x 834 and 842, from wall-46 (y 700) to wall-47 (y 708); _2a1 K-6, level lines between y 703 and 712, from wall-44 (x 1404) to wall-45 (x 1412); _2a2 L-4 and L-5, upright lines between x 1494 and 1503, from wall-48 (y 572) to wall-49 (y 580); _2a4 K-9, level lines between y 1168 and 1176, from wall-52 (x 1435) to wall-53 (x 1445); _2a5 G-11, level lines between y 1424 and 1433, from wall-54 (x 892) to wall-55 (x 901), clear of tree-40; _2a6 J-11 and J-12, upright lines between x 1227 and 1235, from wall-56 (y 1467) to wall-57 (y 1476). Nothing in this folder says that one of the six needs a key or an item, so they stay plain. The blocks, the openings in the walls and the floor stay as they are. Also in: K-6, L-4, L-5, K-9, G-11, J-11, J-12."}]
g=" The shut gate is not drawn (raised)."
cov={
"S1":"The cave ends in a closed dashed outline, no exit; Maiden's Spring and the walls are clean",
"S2":"Gate _2a0 is an open gap between wall-46 and wall-47."+g+" The way to East Ronfaure [S] past the lake is open, no ledge-4 or rock-3",
"S3":"wall-62 closes the way from the rock to the lake shore without a gap, no arrow, as the remark asks",
"S4":"The small Assault gate in the rock stays undrawn: no exit in the data, nothing on the game map; the wall is closed",
"S5":"wall-58 closes the valley from rock to rock, road ends at it, nothing drawn behind; Spore Hollow and its mushrooms gone with that land",
"S6":"Gate _2a1 is an open gap between wall-44 and wall-45."+g+" The blocks join the rock walls",
"S7":"The way to the northern Vunkerl Inlet [S] is open, dashed under the rock, and fades out; nothing left of the closed land south of it",
"S8":"Bare paper south of wall-36, as the land behind wall-58 is left out; clean",
"S9":"Gate _2a2 is an open gap between wall-48 and wall-49."+g+" The way to Batallia Downs [S] goes on and fades out",
"S10":"Road, its ledges and the trees are clean; watch platforms and barricades here are too small to draw",
"S11":"wall-66 closes the valley from rock to rock; its arrow points north-east and is clear of the walls",
"S12":"Gate _2a3, which is locked, is an open gap between wall-50 and wall-51."+g+" Road, ledges, wall-65 with its arrow and the orc tower are clean",
"S13":"River runs through at the former log, stones at I-8 with their arrow, road open without ledge-314 and ledge-315, wall-59 closes J-9; clean",
"S14":"wall-61 closes the valley, its arrow points east; the cave ends in a closed dashed outline, no exit",
"S15":"The road runs between ledge-306 and ledge-307, clean",
"S16":"Road between its ledges, trees clear of it; the small fences here can be walked round and stay out",
"S17":"wall-63 with its arrow and wall-64 reach the river; the river has no crossing at the former log-9; clean",
"S18":"Rock spike with ledge-326 and ledge-327, tree-43 clear of them, arrow at the stones; no crystals; clean",
"S19":"wall-59 meets the rock at both ends, pond and floor behind it are gone; the hills stand on rock",
"S20":"Gate _2a4 is an open gap between wall-52 and wall-53."+g+" The way to Vunkerl Inlet [S] is open and dashed under the rock",
"S21":"wall-60 ends the west way, nothing behind it",
"S22":"Road and ledges clean, platforms too small to draw",
"S23":"The way to La Vaule [S] is open and fades out, the posts of the original are gone",
"S24":"Gate _2a5 is an open gap between wall-54 and wall-55."+g+" tree-40 stands clear of it; the maw's leader ends on its floor",
"S25":"Gate _2a6 is an open gap between wall-56 and wall-57."+g+" ledge-300 and the stones have their arrows, the river runs through, the exit way is open",
"whole":"Same land as the original but for the listed closed ways, gates, three new exits and lost objects; no unlisted road, water or way in the game map, texture or floor; each exit's name is the nearest to its arrow's tip. All seven gates look open (raised)"}
d={"format":"remapster-review-delta/1","summary":"The map does not yet have what the ticket asks: all seven shut gates still show as open gaps between two blocks, also the locked one at H-7. Everything else is as in the last review, and no other fault was found.","remarks":{},"coverage":cov,"new":new,"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
r=open('out/report.md').read()
r=r[r.index('## Routes'):]
def s(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b,1)
s("Walked again near what changed: H-8 to J-8, H-10 to G-12, J-10 to J-12 and the ways round the raised grounds. The other lines are from the last review.","All routes through the seven gates were walked again. The lines without a gate are from the last review; those places have not changed.")
s("the gate is open; wall-66","the gate _2a0 is shut in the game and looks open (raised); wall-66")
s("and the gate at H-7. Clear.","and the gate _2a3 at H-7. That one is locked and looks open (raised). As wall-65 and wall-66 let people go north only, a player without the key item would be misled here.")
s("over wall-61 at J-8, both one way to the east by their arrows. Clear.","over wall-61 at J-8, both one way to the east by their arrows. The gate _2a2 at L-5 looks open (raised).")
s("K-6, L-6: gate and way open. Clear.","K-6, L-6: the way is open, but the gate _2a1 looks open too (raised).")
s("L-9: gate and way open. Clear.","L-9: the way is open, but the gate _2a4 looks open too (raised).")
s("the gate is open, then down","the gate _2a6 looks open (raised), then down")
s("Both arrows read well. Clear.","Both arrows read well.")
s("the gate is open and tree-40 now stands clear of it. Clear.","the gate _2a5 looks open (raised); tree-40 stands clear of it.")
s("six have no line and one is open, all seven with an opening wide enough.","all seven have an opening wide enough in the walls, which is right. What is missing is the gate across it.")
s("three loose ends are new, the","three loose ends are not in the original, the")
s("## What I am unsure of\n\n","""## What I am unsure of

- **What the gates need.** That _2a3 asks for the Sliced Pole comes from the ticket; no file here shows it, and I could not check it. Nor does any file say whether one of the other six needs something, so I asked for them plain.
- **A key beside the gate at H-7.** E-14 puts a red key on the side of a way that needs a key item; R-03 makes such a gate golden yellow. I asked only for the yellow, as the ticket does. An editor may say whether both are wanted.
- **Where each gate stands.** In the data some gates hang at one edge of their blocks, such as _2a4 and _2a6. I asked for the lines about halfway along the blocks, up to about 4 px off, so that the walls run on past them as R-03 wants.
""")
open('out/report.md','w').write("""# Review r0 of 82/0, Jugner Forest [S]

The ticket is not met yet: none of the seven shut gates is drawn. I raised two findings for the decorator, one high (the locked gate at H-7) and one medium (the other six). I looked at all 25 spots and at the whole map beside its original, and found no other fault.

"""+r)
