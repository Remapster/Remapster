import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ways, islands, basins and exits are as good as in the last review. What this ticket asks for is not done yet: the number under The Shrine of Ru'Avitau, the only name on this map that has one, runs through the edge of the ring. Two outer islands are still too dark (for compose), and three blemishes are left."
d['remarks']={}
d['new']=[{"role":"decorator","cell":"H-6/b4","box":[953,787,1093,824],"ids":["exit.zone_line:z3m0","wall-325"],
"severity":"medium","category":"readability",
"title":"Map #1, #2 under The Shrine of Ru'Avitau crosses the ring's edge",
"text":"compose writes Map #1, #2 under the name at about 955 to 1092, 797 to 823. The ring's edge wall-325 and its small bump at 1024,790 run through it from end to end, so the number is hard to read (N-06, E-04). It is what this ticket is for. Right looks like: name and number both at least 3 px clear of every line, the number close under its name. Moving the name straight up does not do it: the number must go up about 35 px to clear the bump, and then Shrine, 114 px wide, runs into the terraces, which leave only about 76 px between them at y 693. labelspot finds no free box for name and number within 420 px of 1024,900. So move the name out with a leader (N-03). One place I tried in a copy of labels.json passes the labels check, number included: the name on one line, its box from 1067,1477 to 1484,1555, below La'Loff Amphitheater. A leader by 1228,1380, 1206,1250, 1166,1121 and 1108,1079 to 1072,1034 comes in through the open south side of the ring and crosses only the dome's edge. There I had moved the anchor into the dome, which moves the exit's arrow too: the arrow of z3m0 must stay at the entrance, 1024,1077. Take another place if you find a nearer one. Leave ring, dome and terraces as they are. Also in: I-6, G-6."}]
d['changes']=[
{"id":"F001","status":"open","why":"Unchanged. In the finished map floor-297 is #ebca86 and floor-294 #e7c47d at their middles, floor-300 and floor-303 are both #f1d9a9, though all four lie at 68 to 71 yalm."},
{"id":"F002","status":"open","why":"Unchanged: each rib is one line and ends in a closed tip short of dome-top."},
{"id":"F003","status":"open","why":"Unchanged: the outer circles of both plinths still run into the ledge beside them."},
{"id":"F004","status":"open","why":"Unchanged: the faint wall-130 still has its bend at 1246,711 and shows as a hook under the walkway."}]
c=d['coverage']
c['F-6']="walkway broken on both sides of the middle island as the data has it; courts, basins and stairs right; the walkway lies 12 yalm over the court but the stairs lead back up, so no red arrow"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
