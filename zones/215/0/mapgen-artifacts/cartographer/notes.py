import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='maze-changes':
        e['text']=e['text'].replace('From the last run, unchanged in this one.','From an earlier run, unchanged in this one.').replace('The west maze is unchanged.','In the west maze two spots changed, see west-plain-mended.')
    if e['id']=='narrow-ways':
        e['text']=e['text'].replace('now (1419,1193)','(1419,1193), now (1360,1202) again')
for i,b,t in [
 ('west-plain-mended',[630,1016,644,1034],"F004, first spot. wall-682 is now a small closed rock of its own, (637,1022)-(641,1030), with no floor inside. The plain's edge, wall-t43ee9.1, runs on in one line by (632,1025) to (633,1030) and meets wall-t43ee9.2 there. The gap between rock and edge is floor, about 5 px from line to line. For the decorator: ways-west has to fill that gap, go all round the rock and reach the edge; the inside of the rock stays pale (F005)."),
 ('west-plain-mended-hill',[752,938,776,976],"F004, second spot. The two stubs are gone. The hill wall-627 meets the plain's edge in one point on each side: wall-t97330.1 in (767,969), by (767,966), and wall-t97330 in (757,973), by (758,970). The hill is open to the rock in the south on purpose: no floor lies there. For the decorator: ways-west has to reach these new lines on both sides of the hill (F005).")]:
    h=[e for e in h if e['id']!=i]+[{'id':i,'for':['decorator','reviewer'],'text':t,'applies_to':{'box':b}}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{'id':'F004','reply':'fixed','text':"Both spots are drawn with the points the finding gives. The drawing of 7/0 is not in my sandbox, so the shapes were drawn from the finding's text and not copied or compared. (1) wall-t43ee9.1 runs on by (632,1025) to (633,1030), and wall-682 is a closed rock of its own, with floor in the gap west of it. The heights of 215/0 show flat ground at about 4 to 5 yalm in the gap and the rock's top at 9.5. (2) wall-627 and wall-t97330.1 meet in (767,969), with (767,966) before it; wall-627 and wall-t97330 meet in (757,973). The point (758,970) before it was kept from the old line, as the finding does not name it. floor-100 follows the lines at both spots. Nothing else changed.",
 'changed':['floor-100','wall-682','wall-t43ee9.1','wall-627','wall-t97330','wall-t97330.1']}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
new='''# Report, 215/0, run of 2026-12-31, round r0

## This round

- **F004** and **ticket-2026-12-31**: both spots in the west plain are put right, in six shapes.
  - E-8 (638,1025): wall-682 is a small closed rock of its own. The plain's edge runs past it in one line, and the gap between them is floor.
  - F-8 (765,971): the two stubs are gone. The hill wall-627 meets the plain's edge in one point on each side, (767,969) and (757,973).
- floor-100 follows the new lines at both spots. The Tor and the rest of the drawing did not change, and the changes that came from master stay.
- The dark ground ways-west is the decorator's (F005). The handoff says where it has to reach.

## Unsure

- The drawing of 7/0 was not in the sandbox. The shapes come from the points in F004, so they were not compared with 7/0. One point, (758,970) on wall-627, is kept from the old line, as F004 does not name it.
- The foot of the rock wall-682 is about 1 px wider in the texture than the outline from F004. The outline was kept.
- `svgq finish` ends "NOT OK" on two checks, as in the last run. reach names the narrow way near (1360,1202), and drops lists drops with no line. No line in this round touches the narrow way; the list of drops was not gone through again.

What follows is the report of the run of 2026-12-29, as it was.

'''
open('out/report.md','w').write(new+r.replace('# Report, 215/0, round r1','# Run of 2026-12-29, round r1',1))
