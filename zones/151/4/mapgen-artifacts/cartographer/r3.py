import json
h=json.load(open('out/handoff.json'))
for d in h:
    if d['id']=='open-ends':
        d['text']="The entrance corridor goes on past the data to the east (y 1178-1190), as on the game map; it is open and fades on purpose. The brief lists no exits."; d['applies_to']={"box":[1020,1174,1062,1194]}
h=[d for d in h if d['id']!='north-ledge']
h.append({"id":"north-ledge","for":["decorator","reviewer"],"text":"The line across the north corridor at y 588 is a ledge, no wall: the floor drops about 6 yalm there, from 61.8 to 55.8, and people can only drop north, down to map 2. The floor beyond it is meant.","applies_to":{"box":[984,574,1000,596]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
n=open('out/notes.md').read()
n=n.replace("round 2","round 3").replace("No notes. F001","No notes. F004: a ledge line across the north corridor at y 588, where the floor drops about 6 yalm to map 2. Round 2, F001")
n=n.replace("- Whether both corridor ends (north, y 576; east, x 1024) are ways to other maps. The brief lists no exits.","- Whether the entrance corridor's east end (x 1024) is a way to another map. The brief lists no exits.")
open('out/notes.md','w').write(n)
json.dump([{"id":"F004","reply":"fixed","text":"A ledge line now crosses the north corridor from (986,588) to (998,588), joined to both walls. The lower height map shows the drop there. The floor beyond is unchanged.","changed":["ledge-4"]}],open('out/replies.json','w'),indent=1)
