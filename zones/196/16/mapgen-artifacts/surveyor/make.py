import json
L="ledges high on the tunnel wall, behind the timbers, 3 yalms and more over the floor; nobody gets up there"
n=lambda box,h:{"op":"notfloor","box":box,"h":h,"why":L}
ids=["0:732","0:738","0:745","0:806","0:1745","0:1752","0:1759"]
json.dump({"format":"remapster-trim/2","trims":[{"name":"mines","why":"the tunnels, chambers and three ponds of the mine; no floor lies over other floor",
"target":[{"source":"main","level":0}],
"ops":[{"op":"cut","above":2.5,"why":"the rock ceilings over tunnels and chambers"},
n([198,256,305,315],[22.9,27]),n([256,238,300,256],[22.9,27]),n([293,216,298.5,226.5],[22.9,27]),
n([178,216,210,245],[30.7,34.6]),n([178,245,190,254.5],[30.7,34.6]),n([261,217.5,267,224.5],[14.6,18.6]),
{"op":"notfloor","ids":ids,"why":"roofs of the open sheds (koya) and lookout towers (yagura) in the chambers"},
{"op":"drop","ids":ids,"why":"the same sheds and towers: chamber floor lies under them, and the game map does not draw them"}]}]},open('out/trim.json','w'),indent=1)
