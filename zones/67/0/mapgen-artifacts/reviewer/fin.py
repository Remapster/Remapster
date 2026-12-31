import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The halls, tunnels, door, ledges and the exit to Bhaflau Thickets follow the data and read well. Nothing is left for a role to fix. The arena in the south lacks a quarter and its west tunnel a piece, because the game's data has neither: that is for the editors."
d['new']=[
{"role":"data","cell":"I-10/a3","box":[1100,1266,1184,1364],"ids":["floor-4","wall-11","wall-12"],"severity":"medium","category":"missing","title":"The arena lacks its north-east quarter",
 "text":"The floor of the round arena stops along two straight edges, at x 1103 and at y 1360, with no line, so the arena looks cut off and not finished. The 3D view of the whole zone shows only empty background there, so the drawing follows the data (F-04). By the surveyor's handoff arena-quarter-missing the zone's three other copies of this arena are round; I did not check those. An editor has to decide: leave it open, or complete the circle after another copy. Also in: H-10, I-11."},
{"role":"data","cell":"G-12/b1","box":[864,1446,930,1506],"ids":["floor-3","floor-4","wall-8","wall-9","wall-10","wall-11"],"severity":"medium","category":"missing","title":"The west tunnel has a gap of 57 px",
 "text":"The west tunnel breaks off at x 868 and goes on at x 925. In 3D each end looks across empty background into the other, at about the same height, so it is one tunnel with a piece missing in the data, and on the map it reads as two dead ends. An editor has to decide, together with the arena: leave the gap, or join the two ends. Also in: G-11."}]
json.dump(d,open(p,'w'),indent=1)
