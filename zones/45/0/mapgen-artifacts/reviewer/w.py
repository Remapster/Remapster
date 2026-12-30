import json
d=json.load(open('stops.geojson'))
B={'I-5':(1088,576,1248,800),'J-8':(1184,976,1444,1140),'G-4':(780,352,912,576),'K-5':(1340,540,1436,604),'H-13':(940,1540,1010,1636),'E-5':(616,630,700,704)}
def pts(c):
    if isinstance(c[0],(int,float)): return [c]
    return [q for x in c for q in pts(x)]
print(len(d['features']))
for f in d['features']:
    P=pts(f['geometry']['coordinates'])
    for k,b in B.items():
        if any(b[0]<=p[0]<=b[2] and b[1]<=p[1]<=b[3] for p in P): print(k,f['properties'],P[0],P[-1])
p='out/review-delta.json'; r=json.load(open(p))
ev=("In this zone nothing stands there: texture (trims L0 and full) shows bare ground, the 3D view shows open slope with plants, "
"the height along y 615 changes by under 2 yalm from x 1145 to 1190 with no ridge, the walkable and reachable floor runs straight across, "
"and the game map draws nothing. In the original the chain begins at the Crag of Mea, which is gone here too. ")
r['new']=[
{"role":"cartographer","cell":"I-5/c2","box":[1158,588,1176,642],"ids":["wall-18"],"severity":"medium","category":"wrong",
"title":"wall-18 stands on open ground: the crystal chain is not in this zone",
"text":"wall-18, (1167,591) to (1167,639), is the wall under the original's crystal chain and came over with its last change. "+ev+"Right: take out wall-18 and leave plain floor. The hillock arch ledge-18 south of it stays. The decorator has the matching finding for crystal-ridge-1."},
{"role":"decorator","cell":"I-5/c2","box":[1158,588,1176,642],"ids":["crystal-ridge-1"],"severity":"medium","category":"wrong",
"title":"crystal-ridge-1 draws a crystal chain that is not in this zone",
"text":"crystal-ridge-1, (1167,591) to (1167,639), came over with the original's last change and shows as a dark, pointed closed shape on open floor. "+ev+"Right: take out crystal-ridge-1 and draw nothing in its place. The cartographer has the matching finding for wall-18."}]
r['summary']="The four exits, both tunnels and the Crag of Mea are gone and every old way ends at a closed wall, as in this zone. One thing is wrong: the crystal chain at I-5, with the wall under it, came over from the original's last change, but does not stand here. The rest is as in the approved original."
r['coverage'].update({
"S4":"crystal-ridge-1 and wall-18 are wrong here: the data and the game map show open ground, both raised; arch ledge-18 fits the hillock in the heights",
"S5":"nothing of the crag is left; arches ledge-18 and ledge-19 fit the two hillocks in the heights, the ground between is open",
"S7":"the east bay is closed, wall-t496fc into wall-tdd6da, along the edge of the texture's ground; road-east ends in the open where the channel in the texture ends",
"S8":"bare paper east of the closed bay: the way east, its name and arrow are gone",
"S9":"the dead end at H-12 ends in a closed round pocket at H-13, wall-t74210 into wall-t64e9f, as in the texture; its way in is open",
"whole":"beside its original the listed places differ as they should, except the crystal chain at I-5, raised; no exit, so no arrow or exit name; the texture strips near (770,1230) and (900,1440) are not walkable, rightly left out"})
json.dump(r,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 45/0, Abyssea - Tahrongi

Two findings, both medium, on one thing: the crystal chain at I-5, (1167, 591) to (1167, 639). It came over from the original's last change, but this zone has only open ground there. `wall-18` is for the cartographer, `crystal-ridge-1` for the decorator. All 9 spots and the whole map were looked at.

## Routes

This map has no exits, so the walk starts on the largest floor and goes near the spots.

- North bay (G-4) to the west pocket (E-5), by G-5 and F-5: open all the way, both ends closed.
- North bay (G-4) to the old tunnel mouth (K-5), by H-5, I-5 and J-5: the crystal chain at I-5 reads as an obstacle on open ground; raised.
- I-5 to the east bay (J-8), by I-6 and J-7: open, the bay is closed.
- East bay (J-8) to the pocket at H-13, by I-9, J-10, J-11, J-12 and H-12: open to the closed end.

## What I am unsure of

- G-4: the game map draws a small bulge on the west side of the north bay, near (786, 538). The data has rock there and the wall follows the ground, so I left it.
- I-5, I-6: the arches ledge-18 and ledge-19 are not on the game map. The heights show both hillocks and H-03 asks for the arch.
- The drops tool lists 27 drops with no line that the original does not have, the tallest 1.5 yalm. I read the list but did not look at each spot. The 68 others, up to 8 yalm at (886, 714), are in the approved original too, so I raised none.
- The lint tool's 14 loose ends and decor-check's 15 overlaps are in the original too. Two of the loose ends are those of wall-18 and go with it.
""")
