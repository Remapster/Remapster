import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The three open findings are fixed: the kerb lines are gone, every sunken channel has its lines, and the steps into the channels are drawn where the data has them. Walls, ways, doors and passages are as they were. Nothing new was found."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"The three parapet paths are gone at all three bridges (F-6, F-7, F-9, F-10, I-7, J-7); the pit outlines alone mark the bridges, which stay open at both ends."},
{"id":"F002","status":"fixed","why":"ledge-1 to ledge-27 follow both sides of every channel and the edge of the four beds and of the low part of the crossing, checked against the height map in each cell. They are open where channels meet and where steps lead in, meet the wall at the barred ends, and the floor is whole."},
{"id":"F003","status":"fixed","why":"Three thin step lines lie at each of the five places, as wide as the channel, and slanted in the arch at G-9 as in the texture. The sixth flight, in the room at M-5, is right too: the texture and the height map show it."}]
json.dump(d,open(p,'w'),indent=1)
