import json
t8=("Four natural ledges, one along each step, each starting on the outer wall: ledge-41 (785,1043) to (813,1050), ledge-42 (1007,1008) to (979,997), ledge-43 (1041,979) to (1060,985), ledge-44 (1235,913) to (1242,941). The floor is unchanged. "
"Three end in the open, where the heights turn to an even slope. One differs from the finding: ledge-43 ends on the standing rock wall-t7109d, not in the open at (1058,982). At x 1056 the ground is still 4.5 yalm below and 6.7 above, right beside the rock, so an open end would show a gap of 2 px where nobody gets up. The way up there goes round the east side of the rock, between it and the basin; it is open in the preview, and svgq reach finds nothing cut off.")
t9="floor-15 and floor-14 have data-covered=\"yes\". In the preview both ways past have dashed sides that fade out. No shape changed."
json.dump([{"id":"F008","reply":"fixed","text":t8,"changed":["ledge-41","ledge-42","ledge-43","ledge-44"]},
{"id":"F009","reply":"fixed","text":t9,"changed":["floor-15","floor-14"]}],open('out/replies.json','w',encoding='utf-8'),indent=2,ensure_ascii=False)
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
for i,b,t in [
 ("hall-ledges-west",[783,995,1010,1052],"ledge-41 and ledge-42 are rock steps about 2 yalm high (F008). Their inner ends stop in the open on purpose: past them the floor climbs evenly, and people walk round. No red arrow is needed."),
 ("hall-ledges-east",[1039,911,1244,992],"ledge-43 and ledge-44 are rock steps about 2 yalm high (F008). ledge-44 stops in the open on purpose, where the floor climbs evenly. ledge-43 ends on the standing rock, as the drop runs right up to it; the way up goes round the east side of the rock, between it and the basin. Keep that narrow way clear. No red arrow is needed.")]:
    h.append({"applies_to":{"box":b},"for":["decorator","reviewer"],"id":i,"text":t})
open(p,'w',encoding='utf-8').write(json.dumps(h,indent=2,ensure_ascii=False)+"\n")
p='out/report.md'; s=open(p,encoding='utf-8').read()
s=s.replace('regeneration run, round r0','regeneration run, round r1',1)
s=s.replace('Nothing else in the drawing changed.','The ticket changed nothing else.',1)
s=s.replace('## Findings of the last run\n','## Findings\n\n- **F008** (fixed): '+t8+'\n- **F009** (fixed): '+t9+'\n\n## Findings of the last run\n',1)
s=s.rstrip()+"\n- The way between the standing rock and the basin at (1080,979) is drawn about 7 px wide from line to line. In the lowest trim the rock is narrower at its foot, so the real way is wider. The rock's outline is left as it was.\n"
open(p,'w',encoding='utf-8').write(s)
