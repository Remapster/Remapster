import json
C,D,R="cartographer","decorator","reviewer"
old={h["id"]:h for h in json.load(open("out/handoff.json"))}
def h(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    return d
out=[
h("reach-is-right-now",[C,D,R],"This replaces reach-is-inverted of the last run. The data now counts the snow field, the pit and the caves as far as the three closings as reached: walkable.geojson is one piece and ends at the closings. The brief's table 'Floor nobody walks' still lists the snow field (floor.0.715e95e6) as not reached; that contradicts walkable.geojson. Draw the field at full strength, without data-unreached."),
h("roots-at-tower-gate",[C,D,R],"Closed: roots (zil_in_hani_m) fill the gate to Delkfutt's Tower, seen in 3D. The reached floor ends on a slanted line from about (203, 190) to (202, 193.6). Behind it, west to x 192, is the way to the tower: nobody reaches it, so by E-11 its floor and walls are left out and the great wall closes the gate. The trim field still shows that way, and the wall preview traces lines on both its sides: do not take them.",[192,189,203,195]),
h("rocks-north-west-cave",[C,D,R],"Closed: six rocks (qf_rock1, qf_rock2, ids 0:1801 to 0:1806) lie across the cave. The reached floor ends at x 143.6, y 171 to 173. The way beyond, west to (115, 163), is left out by E-11. The trim field still shows it. The cave runs on to the rocks: between x 143.6 and 145.4 the picture shows rock over its floor.",[115,161,145.5,174]),
h("rocks-south-east-cave",[C,D,R],"Closed: five rocks (qf_rock1, qf_rock2, ids 0:1807 to 0:1811) lie across the cave. The reached floor ends at y 344.4, x 283 to 285. The way beyond, south to y 357, is left out by E-11. Both trims still show the start of it, to about y 350: it is no floor of this map.",[282,344,286,358]),
h("tower-in-land-only",[C,D,R],"The game map draws Delkfutt's Tower. The trim field removes it, since it hides a cave way; it stands whole in the trim land. The tower itself is a landmark the game map draws and stays on the map; only the way from the gate to it is left out.",[171,181,194,203]),
old["removed-in-field"],
]
json.dump(out,open("out/handoff.json","w"),indent=1)
