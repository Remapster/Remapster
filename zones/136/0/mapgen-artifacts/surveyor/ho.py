import json
tb=[[187,220,190.2,231.2],[273.8,220,278.2,231.2],[249.8,260,254.2,271.2],[300,257.8,311.2,262.2],[212,297.8,223.2,302.2],[265.8,320.8,270.2,332]]
C="cartographer";R="reviewer";D="decorator"
H=[]
def h(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    H.append(d)
h("two-trims",[C,R],"field is the whole map with the six towers standing. stairs is only for the inside of the six towers: everything else in it repeats field, untrimmed, with trees and with the tunnel roofed.")
h("stairs-stray-lines",[C],"The stairs trim traces about 380 lines, nearly all short strokes on cliffs and rocks all over the map. Use only those inside the six towers, whose boxes are in the handoff tower-1 to tower-6; take every other wall from field.")
N=["west plateau, ground at 100 yalms, entrance south","north, ground at 20, entrance south","middle, ground at 60, entrance south","east, ground at 0, entrance east","south-west, ground at 40, entrance east","south, ground at 0, entrance north"]
tb[0]=[185.8,220,190.2,231.2]
for i,(b,n) in enumerate(zip(tb,N),1):
    h(f"tower-{i}",[C,D,R],f"Stone tower ({n} side), a landmark the game map draws in white. The data says players reach its inside: a round room about 4 map units wide at ground level, then a straight flight down to about 11 yalms under the snow, ending at a door. The field trim keeps the tower, the stairs trim opens the room and the flight. The flight runs under the snow and in places under a cliff edge. The steps beyond the door are not reached and stay hidden.",b)
h("south-tunnel",[C,D,R],"The tunnel to Batallia Downs [S] is a covered way: it runs under the cliff from about v 355 to the end of the data. The field trim takes away the cliff in a strip as wide as the tunnel. The game map draws the cliff there and no tunnel, only the arrow. The white strips beside the tunnel are the cut, not edges; the cliff line that stops at the strip on both sides runs on over the tunnel. People reach the floor as far as v 388; the black end is the way out.",[258,354.5,270,397.2])
h("conifers",[C,D],"The field trim removes the crowns of all conifers (round, dark in the stairs trim), as they hid the snow under them. The game map draws no trees. The stairs trim still shows where they stand.")
h("pits",[C,D,R],"Three open pits in the snow with rock sides, about 15 yalms deep, near (308, 212), (236, 332) and (260, 276) in map units. They are dark in the picture and grey on the game map. No floor in them and no water surface in the data.")
h("fort-gates",[C,D],"Two gates of black spires across the narrow ways at (228, 208) and (276, 336). The posts stand on floor and hide a little of it; the way goes through the middle, at the two doors of the brief.")
h("black-fort",[C,D],"A black gatehouse with a closed door, against the southern cliff: a front only, no floor behind it in the data.",[329,309,336,316])
h("black-spires",[C,D],"Black beastmen structures stand on the snow: squat ones of four parts, about 3 map units square, near (244, 228), (234, 257), (216, 286), (324, 268) and (318, 298), and taller spired ones near (212, 253), (275, 265), (280, 302) and (204, 324). Each leaves a hole in the floor; it is an object, not a wall of the land.")
h("drop-holes",[C,D],"Shafts in three cliffs, at (227, 289.5), (265.5, 235) and (244.7, 308.2). At the first one an opening in the cliff face shows from the terrace below. The mesh names call them pitfalls, so they may be one-way drops from the upper terrace. I could not confirm that anyone can go through; the wall line of the cliff runs across them.")
h("sea",[C,D],"The dark surface in the east is the Sea of Shu'Meyo. The data has no water surface for it: the shore in the wall lines is where the floor ends.")
json.dump(H,open("out/handoff.json","w"),indent=1)
