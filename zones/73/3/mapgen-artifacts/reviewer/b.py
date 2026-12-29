import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map shows the halls, rooms and corridors of the game map, with true doorways, stairs and the three platforms added. Walls join, every way is open, and no fault was found."
c=d['coverage']
c['H-8']="door openings and corridors clean; north middle room closed to the south as in the data; its corner 989,995 joins cleanly at zoom 16; east stairs match the texture"
c['G-9']="south-west room, its corridor and the lower side of the west stairs corridor join; doorway at 896,1184 open; corner 931,1181 joins cleanly at zoom 16"
c['G-10']="south hall, west half: closed outline, neck open, as on the game map"
c['H-10']="south hall, east half: closed outline, neck open, clean"
json.dump(d,open(p,'w'),indent=1)
