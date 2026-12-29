import json
W="tunnel ceilings, the ridges over the tunnels, tall rocks and plants over the floor; in boxes, since the two rising exit tunnels have cuts of their own"
ops=[{"op":"cut","above":3,"box":b,"why":W} for b in ([0,0,512,202],[0,202,227.7,214],[0,214,250,232],[262,202,512,232],[0,232,512,241],[0,241,265,245.5],[270.5,241,512,245.5],[0,245.5,512,512])]
E="ceiling of the tunnel past exit z072, which rises east: fixed heights between floor and ceiling, step by step"
N="ceiling of the tunnel past exit z074, which rises north from 4 to 37 yalm: fixed heights between floor and ceiling, step by step"
for b,h in (([227.7,202,235,208],21.7),([227.7,208,229.2,209.7],25),([229.2,208,235,209.7],25.5),([227.7,209.7,229.6,214],27.5),([229.6,209.7,231.2,214],30.6),([231.2,209.7,250,214],34)):
    ops.append({"op":"cut","h":h,"box":b,"why":E})
for b,h in (([250,202,262,217],37.5),([250,217,262,221],33.5),([250,221,262,223],28.5),([250,223,262,225],26.3),([250,225,253,232],23.4),([253,225,254.7,232],20.8),([254.7,225,257,232],17.5),([257,225,262,229.5],14),([257,229.5,262,232],10)):
    ops.append({"op":"cut","h":h,"box":b,"why":N})
ops.append({"op":"cut","h":8.5,"box":[265,241,270.5,245.5],"why":"ceiling over the shelf where the tunnel of exit z074 drops into the tunnel below"})
json.dump({"format":"remapster-trim/2","trims":[{"name":"land","why":"the whole map in one: both plains, the tunnels between them, the chasm with its bridges and ledge ways, and Parradamo Tor","target":[{"source":"main"}],"ops":ops,"tracing":{"reach_yalm":4,"gap_yalm":8,"shortest_line_yalm":14,"city_shortest_line_yalm":8}}]},open("out/trim.json","w"),indent=1)
