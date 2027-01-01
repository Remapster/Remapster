import json
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id']!='broken-stairs']
for e in d:
    if e['id']=='stair-room-north':
        e['text']="The two lines in the round room are the sides of a stair block. It is open in the west at x 1336 (floor 24) and reaches the door at x 1374 (floor 28.5). Stairs from x 1336 to 1358, between y 826 and 838, broken at x 1350, where ledge-49 runs across. The short lines at x 1374 are the sides of the 4 yalm door; lint calls them stubs."
    if e['id']=='stair-room-south':
        e['text']="The same stair block and door as in the northern stair room: stairs from x 1336 to 1358, between y 1146 and 1158, broken at x 1350, where ledge-50 runs across."
def ent(i,box,led,y,ex):
    return {"applies_to":{"box":box},"for":["decorator","reviewer"],"id":i,"meant":True,
     "text":f"broken-stairs-ledges: {led} runs right across the stair at x 1350, from side to side, on purpose. High side in the east, about 1.9 yalms. Tried in the game: people get down to the west, not up again. So reach finds the exit {ex} cut off from the rest of the map, and that is right: people come in there and drop down, and nobody walks from the halls to it. Its floor and walls keep their full strength, as it has an exit (F-03). It needs a small red one-way arrow (E-09) pointing west, crossing at (1350, {y}); the stair is 12 px wide from line to line, about 9 px free. Draw no rubble."}
d+=[ent("ledge-stair-north",[1334,820,1422,844],"ledge-49",832,"to Cloister of Frost (z5o8)"),
    ent("ledge-stair-south",[1334,1140,1452,1208],"ledge-50",1152,"to Qu'Bia Arena (z5o4)")]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
