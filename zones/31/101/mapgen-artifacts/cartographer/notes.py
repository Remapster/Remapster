import json
ids=["ledge-9","ledge-10","ledge-11","ledge-12"]
json.dump([{"id":"F001","reply":"fixed","text":"All four drops are there in heightmap.arena and have a pale ledge (data-unreached) ending on wall-10. North cleft: ledge-9 along the west side (11.5 to 8 yalms), from the cleft's north tip to (745,909); ledge-10 at the shelf's end (8 to 4 yalms), by (762,935), (762,912) to (776,912). South cleft: ledge-11 round the grass shelf (8 to 5 yalms), from (780,1102) to (742,1136); ledge-12 at the second rise (5 to 8 yalms), from (749,1156) to (783,1153). The ends are moved by a few px to meet wall-10.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
e=[x for x in h if x['id']=='west-terrace'][0]
a="with its ledges and two side clefts."
assert a in e['text']
e['text']=e['text'].replace(a,a+" Each cleft has two ledges across it, at drops of 3 to 4 yalms (ledge-9 to ledge-12); nobody is known to use them, so they need no arrow.")
json.dump(h,open('out/handoff.json','w'),indent=2)
r=open('out/report.md').read()
old="There were no remarks and no findings. The map"
assert old in r
r=r.replace(old,"""## This round
- ticket-2026-12-31 and F001: followed. The height map shows all the named drops as sharp edges, so each has a ledge (W-05), pale like the rest of the terrace (F-03).
  - North cleft, F-7: ledge-10 at the end of the shelf (8 to 4 yalms). ledge-9 along the higher west side (11.5 to 8 yalms), which only F001 names.
  - South cleft, F-9: ledge-11 round the grass shelf (8 to 5 yalms), ledge-12 at the second rise along y 1157 (5 to 8 yalms).
  - Their ends are moved by a few px to meet the cleft walls.
- Nothing else in the drawing was changed. The list of drops with no line still has 55 entries beside floor in the data; the tallest are at the outer rock and the black plane, and were not looked at again one by one.

## From the first run
The map""")
open('out/report.md','w').write(r)
