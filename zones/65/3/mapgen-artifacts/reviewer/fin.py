import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map is sound: walls, terraces, ramps, bridges, doors and passages fit the heights, and every way is open. "
"The one real fault is the one-way arrow at the bank in K-9: it is far bigger than the chamber, and its border bleaches the lines round it. "
"What the terrace in the north-west corner of the west court shows is right: its ends stand 5 to 7 yalm over the ground, so the ledge stays closed.")
d['new']=[
{"role":"compose","cell":"K-9/a2","box":[1328,1088,1362,1190],"ids":["drop-bank"],"severity":"medium","category":"readability",
 "title":"The one-way arrow is too big for the chamber and bleaches the lines under it",
 "text":"The arrow drop-bank is about 96 px long and the chamber below the bank only about 35 px from north to south. So its head does not lie in the chamber with room round it (E-09) but at the far end of the tunnel south of it, 1346,1165 to 1347,1187, wider than that tunnel. It reads as if the tunnel worked one way; its floor is level with the chamber, about -14.6. The light border also bleaches the ledge wall-57, the very bank it explains, and the walls wall-17, wall-18 and wall-25 beside it to grey, though a halo should take away no line (L-06). The decorator cannot mend this: a stencil keeps its own size (L-06), and no turn I tried on paper is clearly better. Right would be a shorter arrow for narrow places, its tail near 1348,1106 and its head near 1342,1136, and a border that lies under the wall lines. The editors decide whether there is to be a smaller size. Also in: J-9."},
{"role":"decorator","cell":"K-9/a2","box":[1340,1112,1356,1132],"ids":["drop-bank"],"severity":"low","category":"correctness",
 "title":"The arrow's anchor lies 7 px south of the bank",
 "text":"The arrow drop-bank is anchored at 1347,1127, but the ledge wall-57 passes x 1347 at y 1120, and the heights drop there too (-10.9 at y 1118, -14.4 at y 1122). E-09 puts the anchor where the arrow crosses the edge. Right: the anchor at 1347,1120, with the same turn, which also brings the head a little out of the way in the south."},
{"role":"decorator","cell":"G-7/c3","box":[884,905,908,919],"ids":["house-north","house-south","house-west","house-east"],"severity":"low","category":"design",
 "title":"Slivers of floor show between the houses' fill and their walls",
 "text":"The paper fill of the four closed houses stops short of the wall lines, so thin darker wedges of floor show at their corners, clearest in house-north at 887,908 and 905,913. Inside a house nobody enters there should be paper only (L-01). Right: the edge of each fill runs along the middle of the wall lines round it, wall-21 and wall-36 for house-north, wall-11 and wall-37 for house-south, wall-13 and wall-53 for house-west, wall-15 and wall-54 for house-east. Also in: G-8, H-8, I-9."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
