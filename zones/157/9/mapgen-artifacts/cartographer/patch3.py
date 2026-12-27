import json
s=open('scratch/build.py').read()
s=s.replace(",hole=1)",")").replace(" {hNE} {hSE}'","'").replace("L966,1082 Z '+hSW)","L966,1082 Z')")
s=s.replace("L1172,1160 L1184,1162 L1162,1184 L1160,1172 L1145,1174","L1173,1160 L1160,1173 L1145,1174")
open('scratch/build.py','w').write(s)
H=[h for h in json.load(open('out/handoff.json'))]
for h in H:
    if h['id'].startswith('well-'):
        h['text']="F001: the ring round the middle of the spiral stairs is a rim about 1.6 yalm high that people cannot climb. It is a wall line with plain floor inside, no hole and no pit, as the game map leaves the middle plain. The way down is the flight."
        h['meant']=True
    if h['id']=='basin-pool':
        h['text']="The basin has walls and no floor on purpose: its bottom lies 3.5 yalm under the hall behind a rim, the data flags it as water and the game map fills it grey-green. It needs the pool, or it reads as solid. F002: its far end is now blunt, (1174, 1145), (1173, 1160), (1160, 1173), (1145, 1174), without the jambs of the honeycomb door; water.basin has to follow this outline. The door shuts it off from the southeast chamber."
        h['applies_to']={"box":[1111,1111,1175,1175]}
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"Took data-hole off the three rings and closed the floor inside them. The rings stay as the line of the rim; no data-pit.","changed":["wall-16","wall-20","wall-14","floor-1","floor-2"]},
{"id":"F002","reply":"fixed","text":"The two points are gone. The pool ends blunt at (1173, 1160) to (1160, 1173), about 14 px clear of the southeast chamber's wall. The handoff gives the decorator the new outline for water.basin.","changed":["wall-6"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0","round r1").replace("There was no feedback and no finding. I drew","""## This round
- F001: the middles of the three spiral stairs are plain floor inside their rim, no longer holes.
- F002: the pool has a plain, blunt far end. The decorator's water has to follow it.

## The drawing
There is no feedback. I drew""")
i=r.index("- The open middle of each"); j=r.index("- E-03 asks"); r=r[:i]+r[j:]
open('out/report.md','w').write(r)
