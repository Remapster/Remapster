import json,sys
W="ledges, arch tops and pillar feet on the walls, over 3 yalms above the floor at %s: nobody can get onto them"
nf=lambda b,h,w:{"op":"notfloor","box":b,"h":h,"why":W%w}
t={"format":"remapster-trim/2","trims":[{"name":"halls","why":"the halls, corridors and small rooms of the whole map with the ceilings off; no walkable floor lies over other floor, so one trim shows it all",
"target":[{"source":"main","level":0},{"source":"main","level":1,"box":[336,285,342,291]},{"source":"main","level":1,"box":[336,205,342,211]}],
"ops":[{"op":"cut","above":float(sys.argv[1]),"why":"the ceilings of the halls and corridors, and the upper parts of the leaning walls that hide the edge of the floor"},
{"op":"keep","names":["gar_funsui01p3","gar_funsui01p4"],"why":"the fountain in the middle of the great hall: the game map draws it"},
nf([160,180,272,320],[19.2,24.2],"16 (west and middle)"),
nf([272,203,297,245],[19.2,24.2],"16 (north hall)"),
nf([268,275,287,331],[19.2,24.2],"16 (room and corridors in the south)"),
nf([249,320,268,331],[19.2,24.2],"16 (dead end in the south)"),
nf([296.5,180,336,315],[28.8,32.5],"24 (eastern halls)"),
nf([180,328,205,345],[28.8,32.5],"24 (first hall)")]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
