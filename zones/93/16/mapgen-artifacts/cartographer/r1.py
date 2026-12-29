import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
  if e['id']=='terrace-ledges':
    e['text']="ledge-1 and ledge-2 are the edges of the upper rock terraces, about 2 yalms high. ledge-3 and ledge-4 are the steep fronts of the lower terraces under them, about 2.2 yalms high. Their free ends are meant: there the edge becomes a gentler slope, which the walkable floor counts as walked. The game map does not draw them. The north end of ledge-4 stays blunt, as the pillar and ledge-2 are too near for compose to taper it."
  if e['id']=='terrace-foot':
    e['text']="Drops left without a line on purpose: the gentler flanks of the lower terraces beside ledge-3 and ledge-4, the last steep 4 px at the east end of the upper north terrace, near (1061,989), and a strip about 2 px wide along the east wall, near (1123,1064), where a line would merge with the wall."
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"You are right: at the fronts the ground falls about 2.2 yalms within 1 px; my handoff was wrong to call that a slope of 45 degrees. ledge-3 (north) and ledge-4 (east) now run along the two fronts, on the course the heights give, and end in the open where the flanks get gentler. ledge-1 and ledge-2 are unchanged and the flanks have no line. ledge-4 starts at (1112,1044), 1 px beside your point, to keep clear of ledge-2. Handoff corrected.","changed":["ledge-3","ledge-4"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';t=open(p).read()
t=t.replace("map 93/16, round r0\n\nThere were no remarks and no findings to answer.","map 93/16, round r1\n\n## This round\n\nF001, fixed: the steep fronts of the two lower terraces have a ledge each, `ledge-3` in the north and `ledge-4` in the east. In r0 I took these fronts for walkable slopes; the heights show a drop of about 2.2 yalms within 1 px. Nothing else in the drawing changed. The new text in the brief only repeats my own handoff.\n\nThere are no remarks.")
t=t.replace("and the edges of the two upper terraces as ledges.","and ledges at the edges of the two upper terraces and at the fronts of the two lower ones.")
t=t.replace("- The slope of the lower terraces, and","- The gentler flanks of the lower terraces, and")
t=t.replace("If they cannot, each ledge should run","If they cannot, `ledge-1` and `ledge-2` should run")
t+="- The north end of `ledge-4` is blunt, not tapered: the pillar and `ledge-2` are within about 6 px of it.\n"
open(p,'w').write(t)
