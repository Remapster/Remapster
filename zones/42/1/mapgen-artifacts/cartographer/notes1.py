import json
json.dump([{"id":"F001","reply":"fixed","text":"floor-4 is plain floor on floor-L0. wall-t4663d and wall-1 go on as solid walls along the way and meet at (888,1160), so its end is closed. The shut gate at the mouth is not drawn; the handoff names it.","changed":["floor-4","wall-t4663d","wall-1"]}],open('out/replies.json','w'),indent=1)
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='west-way-open':
        e['id']='west-way-closed'
        e['for']=['decorator','reviewer']
        e['text']="The west way is closed at its end (F001): no exit or passage leads on from it in this zone, so it gets no exit label. Known difference from the game map: that draws a line across the mouth, where a shut wooden gate stands from about (942, 1097) to (951, 1106). The drawing leaves the mouth open, as F001 asks for the way to stay walkable floor."
json.dump(h,open(p,'w'),indent=1)
p='out/report.md';t=open(p).read()
t=t.replace('round r0','rounds r0 and r1').replace('No remarks and no findings this round. Only',"No remarks. In r0 only").replace("Everything else is the original's","- **F001, west way, G-9 (r1):** fixed. The way is plain floor now, with solid walls along its sides and round its end.\n\nEverything else is the original's")
i=t.index('- **West way');j=t.index('- The shops')
t=t[:i]+"- **Gate at the mouth of the west way:** a shut gate stands there and the game map draws a line across. The drawing has none: whether the gate opens for players is not in the data here.\n"+t[j:]
open(p,'w').write(t)
