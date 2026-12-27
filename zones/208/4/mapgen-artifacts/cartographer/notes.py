import json,os
b=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/out/'
h=json.load(open(b+'handoff.json'))
for x in h:
    if x['id']=='west-hall-end': x['text']="The hall stops at the data's edge with no exit or passage. Its last 27 px, x 576 to 603, are in context, so that floor and walls fade out, as on the game map and on map 7 (F006). The hole cuts this part off from the rest of the halls, so the check calls it an island. It keeps full lines because the game map draws it. No label or arrow belongs here."
    if x['id']=='pit-in-hall': x['text']="A hole broken through the hall floor, onto the end of the tunnel loop about 21 yalm below, with a natural line (F005). It reaches from wall to wall: the rims the data has there are 1 to 3 px, and the hole's line lies against the walls. The tunnel's end lies straight below it, a few px wider on the west side; no dashed line is drawn for that. It is a hole, so it gets no red arrow."
json.dump(h,open(b+'handoff.json','w'),indent=1,ensure_ascii=False)
json.dump([
{"id":"F005","reply":"fixed","changed":["wall-t3d805","floor-5"],"text":"wall-t3d805 is rm-s-wall now, still closed and with its hole mark. Its north and south sides moved 2 px in, to y 885 and 936, so that the uneven line does not poke out past the hall's walls; the lines still touch and no floor shows between them in the preview."},
{"id":"F006","reply":"fixed","changed":["floor-9","floor-5","wall-t0edea","wall-t1189a"],"text":"The last 27 px of the hall, x 576 to 603, are floor-9 in context now, and both walls end at x 603: compose fades floor and walls. It is 27 px and not 32 because at x 608 the north wall ended 4 px from the tunnel's wall, and compose then did not carry it on."}],open(b+'replies.json','w'),indent=1)
r=open(b+'report.md').read()
a=r.index('## This round'); z=r.index('## Drawn')
r=r[:a].replace('r1','r2')+"""## This round
- F005, fixed: the hole in the west hall has a natural line. Its north and south sides moved 2 px in, off the hall's walls.
- F006, fixed: the west end of the hall fades out over its last 27 px, which are in `context` now.
- The new part of the brief only hands on the note on the sill and lists F001 as settled. Nothing else changed.

## Earlier rounds
- F001, fixed in r1: the ledge `ledge-1` at the rock sill across the north tunnel, 1.5 to 1.9 yalm high.

"""+r[z:]
open(b+'report.md','w').write(r)
