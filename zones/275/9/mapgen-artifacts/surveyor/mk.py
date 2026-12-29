import json
nf=lambda box,h,why:{"op":"notfloor","box":box,"h":h,"why":why}
c="door heads, wall brackets and wall ledges 6 yalm and more over the floor (150) of the round chamber: carving nobody can stand on"
ops=[{"op":"cut","above":3,"why":"ceilings, beams and door heads over the halls, chambers and corridors"},
 nf([248,192,264,208],[156,190],c), nf([232,224,248,240],[156,190],c), nf([200,240,216,256],[156,190],c),
 nf([264.5,210,295.5,240],[165,195],"door heads, brackets and pillar tops over the square hall (floor 160), and a ledge at 186 under its ceiling that is only in the collision data"),
 nf([217,256,248,272],[164,195],"door heads, brackets and the tops of the slanting walls over the low end of the long hall (floor 160)"),
 nf([217,272,248,287],[173.5,195],"the two big wall brackets (174 to 178) and wall tops beside the ramp, which climbs from 160 to 170"),
 nf([216,287,248,311],[175.5,202],"door heads, brackets and wall ledges over the high end of the long hall (floor 170)")]
json.dump({"format":"remapster-trim/2","trims":[{"name":"halls","why":"the two halls, the three round chambers and the corridors between them; the map has one storey","target":[{"source":"main","level":0}],"ops":ops}]},open('out/trim.json','w'),indent=1)
