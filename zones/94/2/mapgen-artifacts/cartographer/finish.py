import json
p='out/drawing.svg';s=open(p).read()
assert s.count('id="auto"')==1
open(p,'w').write(s.replace('id="auto"','id="wall-t475e6.1"'))
p='out/handoff.json';h=json.load(open(p))
e=[x for x in h if x['id']=='river-banks'];assert len(e)==1
t=e[0]['text'];old="The north end is open on purpose, as on the game map.";assert old in t
e[0]['text']=t.replace(old,"Both ends are open on purpose: the banks are two lines (wall-t475e6 in the west, wall-t475e6.1 in the east) that stop apart, in the north at y 440 and in the south at (1581,755) and (1613,755), with no line across (S-05, remark blacktea-south-end-open, finding F007). For the decorator: water.blacktea-river has to fade out at the south end as it does in the north. If it still ends there in a hard edge, give it the same open end.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F007","reply":"fixed","text":"The piece across the south end is gone. The west bank (wall-t475e6) ends at (1581,755), the east bank (wall-t475e6.1) at (1613,755); their course and the open north end are as they were. The preview shows both ends tapering, with nothing between them. The water is not in my sandbox, so I could not see whether it fades out there; the handoff river-banks asks the decorator to see to it.","changed":["wall-t475e6","wall-t475e6.1"]}],open('out/replies.json','w'),indent=2)
p='out/report.md';r=open(p).read()
a=r.index('Regeneration run.');b=r.index('## Drawn (from the last run)')
r=r[:a]+"""Regeneration run. The drawing goes on from the last run; only the line of the Blacktea River was changed.

## Remarks and findings

- blacktea-south-end-open and F007: done. The line across the river's south end is gone. The banks are two lines now, wall-t475e6 (west) and wall-t475e6.1 (east), which stop apart at (1581,755) and (1613,755). Their course and the north end are as before.
- islet-paler-line: done in the last run and kept (wall-t28aa7).
- grove-yard-paler-lines: done in the last run and kept (wall-t8715a, floor-2).

"""+r[b:]
r=r.rstrip()+"""
- Whether the river's water fades out at the south end: the water is the decorator's and not in this sandbox. The handoff river-banks asks for it.
- `svgq.py finish` still lists 19 drops with no line, and ways to 94/1 with no floor, in parts this run did not change. The drops were not looked at again one by one; the ways are the wooded banks of the handoff wooded-land.
"""
open(p,'w').write(r)
