import json
C=["cartographer","reviewer"]
def e(i,t,f=C,b=None):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    return d
H=[
e("rock-tops","walkable.geojson and floor-L0/L1 also count the top of the solid rock (about 12 yalm over each tunnel), base plates outside the walls and upper wall slopes as floor. None of it is floor: draw only the tunnels, the chambers and the two western passages as the tunnels trim shows them. The game map draws the same."),
e("outer-slabs","Pieces of base plate and rock still stand outside the tunnels in the picture and get wall lines: the L shapes at x 272-304 y 211-272, x 240-272 y 243-277, x 304-336 y 208-240, the strips x 268-273 y 283-304, x 298-304 y 297-304, and the border along x 208-212, x 301-304 and y 329-336 in the south. Cut these lines, draw no floor there."),
e("level-1-pieces","The level 1 pieces in the brief are rock slopes and wall tops over the tunnel edges, not bridges. Draw none on floor-L1 and no dashed walls under them. The two large ones, P6 and P41, are the rock over the western passages."),
e("h7-pool","P34, said to cross the floor, is the sloped rim of an invisible collision shape over the pit in the middle of the chamber. Nothing is drawn there in the game's shapes and it is no bridge.",C,[249,222,259,234]),
e("pits","The dark hollows at the bends (G-6, I-6, G-7, H-10, J-8, I-9, K-8, J-9, K-9) are pits 1 to 2 yalm deep in the drawn rock. An even, invisible collision plate lies over them, so people walk across: floor. The plates run on behind the rock wall; there the wall is the edge, not the plate."),
e("west-passages","Both ways to 205/2 leave through the rock at x 176. The rock over them is cut away; the floor ends there at the cut of the data, so leave both open.",C,[176,186,196,264]),
e("g10-tunnel","This tunnel piece has solid rock at both ends (224,304 and 240,320), so nobody gets in, and the game map does not draw it. It stays in the trim as floor nobody reaches; its straight ends are where the piece stops, no exits.",C,[219,303,241,328]),
e("behind-exit","The exit to Yhoator Jungle is at (352,276). The tunnel south of it, round to a straight end at (336,288), lies behind the zone line. The game map ends its way near the exit. It is the way past the exit, not a loop to J-9: rock closes the gap at x 331-336.",C,[336,276,363,298]),
e("removed-shapes","No shape the game map draws is removed. Removed are the rock mass and ceiling over and between the tunnels.",["reviewer"]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
