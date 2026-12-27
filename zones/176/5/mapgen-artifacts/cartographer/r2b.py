import json,re
p='out/drawing.svg'; s=open(p).read()
assert s.count('M1029,1112 L1037,1112')==1
s=s.replace('M1029,1112 L1037,1112','M1025,1110 L1030,1112 L1037,1112'); open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
T={'tunnel-ledges':"Four ledges the game map does not show: drops of about 1.1 to 2 yalm on the way down to the south cavern. They cross the way from wall to wall on purpose, because the steps do. At the east end of ledge-1 and the west end of ledge-3 the last few px are steep ground and not a step, too narrow for a way. People get down over them; whether they can get back up is not known from the data. They are no stairs.",
'rock-door':"Door _4w9 is two short straight lines across the tunnel, wall-1 and wall-2, with an opening of 15 px, as on the other maps of the zone. The game map draws no door there.",
'wall-shafts':"The narrow holes high in the rock round the west ends of both caverns, and the two low roped-off hollows at (1128, 695) and (999, 1352), are left out on purpose: the wall runs across their mouths, as on 176/1 and 176/4. The data counts them as walkable floor."}
for e in h: e['text']=T.get(e['id'],e['text'])
json.dump(h,open(p,'w'),indent=1)
json.dump([
{"id":"F004","reply":"fixed","text":"ledge-1 now ends on wall-tefec8 at the shared point (1075, 1088). ledge-3 had a similar end, 3.5 px short of wall-t78e15 with a small hook in the preview, so I ended it on that wall too, at (1025, 1110).","changed":["ledge-1","ledge-3","wall-tefec8","floor-1"]},
{"id":"F005","reply":"fixed","text":"Both hollows are gone, floor and outline: the wall runs straight past them, from (1119, 704) to (1136, 705) and from (1008, 1342) to (990, 1342). The handoff wall-shafts names them as left out.","changed":["wall-ta77b8","wall-t74260","floor-1"]},
{"id":"F006","reply":"fixed","text":"Both walls run past the door, and two short straight lines at y 896 stand in the tunnel: wall-1 from (1135, 896) to (1145, 896) and wall-2 from (1170, 896) to (1160, 896). The opening is the same 15 px as before.","changed":["wall-1","wall-2","wall-tefec8","wall-t78e15","floor-1"]}
],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
i=s.index('## Findings'); j=s.index('## Drawn')
s=s[:i]+"""## Findings
- F004, fixed: ledge-1 ends on the wall. ledge-3 had a similar end just short of the wall, so I joined it too.
- F005, fixed: the two low hollows are gone; the wall runs straight past them.
- F006, fixed: door _4w9 is two short straight lines from the walls.
- F001 and F003 were settled in r1.

"""+s[j:]
s=s.replace('round r1','round r2')
def line(start,new):
    global s
    assert s.count(start)==1,start
    i=s.index(start); j=s.find('\n',i); s=s[:i]+new+s[j:]
line('- Four ledges in the tunnel','- Four ledges in the tunnel at H-9, across the way from wall to wall.')
line('- Door _4w9:','- Door _4w9: two short straight lines, an opening of 15 px (4.7 yalm).')
line('- The narrow holes high','- The narrow holes high in the rock and the two low roped-off hollows are closed off by the wall; the game map has none of them.')
line('- The checks still list','- The checks still list some short drops at the banks and rock edges. I left these as they are.')
open(p,'w').write(s)
