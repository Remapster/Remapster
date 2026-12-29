import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The new parts of this zone are in place: the north area, the two ways to Grauberg [S] with their gates, the tower at K-6 and the closed way at E-12. Everything else is as on the original. Two small points for the decorator are left: a road in the new bay at F-11 and the boulders at H-5."
d['coverage'].update({
"S2":"the way in from G-5 follows the bank; the boulders at door _2i4 are set by guess although the data shows them, see the finding. reach names them as covering the way: the game has it blocked there too",
"S3":"the new area is closed all round, the small outlines stand on raised spots; road.north-round runs along the road of the texture",
"S5":"gate.rolanberry stands on the stone gate of the texture, open at door _2i0, so no wall line is needed there; exit as on the original",
"S6":"the hut stands where the texture shows it on the south bank; the tower at place 13 is on the bank top and too small to draw",
"S10":"floor and walls fit; place 10 is a tower on the bank top, place 17 one small object, both rightly without a change",
"S11":"gate.beadeaux stands on the gate of the texture, open at door _2i1, so no wall line is needed there; exit as on the original",
"S12":"wall-10 is right: seen from above and from 624,1488 the palisade runs from bank to bank without a gap. The fence at y 1492 leaves more than half of the way open and is rightly left out; nothing is drawn behind",
"S15":"the new bay and the way south follow the foot of the bank, the gate is open at door _2i3; the road in the bay is missing, see the finding",
"S16":"wall-8 and wall-9 follow the bank, gate.grauberg-east is open at door _2i2; floor-6 follows the bend east, the texture has no road here; the backdrop hill is rightly left out",
"whole":"beside the original only the listed places differ, the pools and names are the same. Each arrow points the way of its exit and has its own name nearest to the tip. The one thing no change covers is the road in the bay at F-11"})
d['new']=[
{"role":"decorator","cell":"F-11/d1","box":[812,1314,828,1362],"ids":["road.southwest","road.north-round"],"severity":"low","category":"missing","title":"The road in the new bay at F-11 is not drawn",
"text":"The texture (texture with --filter dark) shows a road on the new ground, of the same kind as those drawn: from about 825,1316 south by 821,1328 and 817,1344 to 815,1360. It is a separate piece and does not join road.southwest, which ends at 797,1287. The road of the other new area, road.north-round, is drawn, so this one looks forgotten. Right is one more rm-f-road piece along that line, about 8 px wide like road.north-round, with nothing added between the two roads."},
{"role":"decorator","cell":"H-5/b3","box":[992,650,1006,666],"ids":["boulder.north-way-1","boulder.north-way-2"],"severity":"low","category":"correctness","title":"The boulders at door _2i4 stand beside their real place",
"text":"The two circles are a guess, but the data shows the spot (mg view from 998,658 straight down with --height 0; height map at zoom 12). Two round ends of the bank, at 998,653 and 998,662, each about 5 px wide, leave a gap from y 656 to 659, and the boulders are a row of small rocks in that gap, the largest at 998,657. The circles at y 654.5 and 660.5 lie on the ends of the bank and meet where the gap is. Right is a mark centred on the gap at 998,657.5, so that it reads as rocks in the narrowest part of the way."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 90/0

All 16 spots and the whole map were looked at. Two findings, both low, for the decorator: the road in the new bay at F-11 is missing, and the boulders at H-5 stand beside their real place.

The surveyor and the cartographer disagree on the palisade at E-12. Seen from above and from the north it closes the way from bank to bank, so wall-10 is right.

Unsure:
- Whether and when players can pass the boulders at door _2i4. The game has a door there. The area behind it is drawn as open to players, on the word of the floor data; the game map does not show it.
- Whether people can enter the hut at F-5. It is drawn closed.
- `drops` lists 1368 drops with no line beside walked floor. Those looked at, the tallest, are towers and gates or the banks beside them. The rest were not gone through one by one.
""")
