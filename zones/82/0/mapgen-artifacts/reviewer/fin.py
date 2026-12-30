import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"S26":"Gate with its opening, way south open; the trunk of tree-40 stands on the gate's east block (raised)",
"whole":"Same land as the original but for the closed ways, gates, three new exits and lost objects, all as listed; every exit has its name near the arrow's tip; no unlisted road, water or way in the game map or texture"})
d['summary']="The map has everything the seven new remarks ask for: three palisades closed to the rock or the shore, the ledge at J-11, the river running through at four places without its logs, eight one-way arrows, and the name Batallia / Downs [S]. The land behind the closed palisades is still left out. Only one blemish was found: a tree trunk on the gate at G-11."
d['remarks']={
"cartographer:palisades-to-the-rock":"followed","cartographer:southeast-bank-ledge":"followed","cartographer:river-gaps-closed":"followed",
"decorator:palisade-one-way-arrows":"followed","decorator:gone-logs":"followed","decorator:stone-crossings-one-way":"followed","decorator:batallia-line-break":"followed"}
d['new']=[{"role":"decorator","cell":"G-11/c3","box":[888,1374,920,1429],"ids":["tree-40"],"severity":"low","category":"readability",
"title":"The trunk of tree-40 stands on the gate",
"text":"The foot of tree-40, about (904, 1416) to (904, 1427), lies over the upper line of the gate's east block wall-55 and reaches into the block. The tree comes from the original, which has no gate there. The gate is new here (place 1), and the texture shows only its wooden block at that spot. Right is: the whole tree clear of the gate, on the open floor just north of it, about 7 px higher, still clear of the rock line above its tip and of ledge-324."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 82/0, Jugner Forest [S]

All 27 spots and the whole map beside its original were looked at. All seven new remarks are followed. One new low finding: the trunk of tree-40 stands on the gate at G-11.

## Routes

Only the routes near what changed were walked.

- East Ronfaure [S] to the middle of the forest, F-5, G-6, G-7: the gate is open; wall-66 closes the valley at G-6, and its arrow lets people go north-east only. The other way round leads along the lake to H-6, H-7 and the gate at H-7. Clear.
- The middle to Batallia Downs [S], H-8, I-8, J-8, J-7, K-5, L-5: over the stones at I-8 and over wall-61 at J-8, both one way to the east by their arrows. Clear.
- J-6 to the northern Vunkerl Inlet [S], K-6, L-6: gate and way open. Clear.
- I-6, between the lake and the rock: wall-62 closes it with no arrow, as the remark asks. Clear.
- K-9 to Vunkerl Inlet [S], L-9: gate and way open. Clear.
- The southern Vunkerl Inlet [S] to the north, I-12, J-12, J-11: the gate is open, then down over ledge-300 to the north, or east over the stones. Both arrows read well. Clear.
- The middle to La Vaule [S], H-10, G-11, G-12: the gate is open; tree-40 stands on it (raised).
- West to E-11: wall-60 ends the way, nothing behind it. Clear.

## Checks

- Reach calls the exits to Batallia Downs [S] and the northern Vunkerl Inlet [S] not reachable. The remark palisades-to-the-rock expects that: people get over wall-61.
- Doors: six have no line and one is open, all seven with an opening wide enough.
- Decor: the road runs through wall-61, where people do get over.
- Drops: the tallest in the list are the edges of watch platforms. The arrows now show five of the ways over; the other platforms are too small to draw. I did not look at every line of the list.
- The road at J-7 (trail-1), which the decorator asked about, is the same as on the original there. The two differ only where the road ends at wall-58.

## What I am unsure of

- **Back from the east.** With wall-61 one way and wall-62 closed, the map shows no way on foot from Batallia Downs [S] or the northern Vunkerl Inlet [S] into the rest of the forest. The remarks say so, and the data of unseen walls has lines along both palisades. Someone who knows the zone in the game could confirm it.
- **The arrow at G-6 (wall-66).** The cartographer asks an editor to confirm it. The height map shows the ramp on the south-west side and the platform on the other, as the remark says.
- **Spore Hollow.** The game map still prints the name; it stays left out, as in the last review.
- **East bank at J-11.** The step of ledge-300 goes on for a few px on the other bank, about (1268, 1421) to (1275, 1421), and then becomes a slope. The remark wants no line there, so I raised nothing.
""")
