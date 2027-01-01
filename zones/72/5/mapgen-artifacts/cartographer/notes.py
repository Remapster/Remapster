import json
h=json.load(open('out/handoff.json'))
h.append({"id":"pale-terraces","for":["decorator","reviewer"],"text":"The low terrace at the end of each great hall is a part nobody can reach, so its outer walls are pale: wall-9.2 (north), wall-11.2 (east) and wall-12.2 (south) have data-unreached, as the remark ticket-2026-12-31 asks. Each is a piece cut out of the old wall-9, wall-11 and wall-12 where the ledge meets it; no line moved. The ledges, the walls of the halls, the floor and the two columns on each terrace stay at full strength, because the remark names the outer walls only. F006 had also named the columns. No red arrow belongs here. The pale walls stand first in their groups on purpose: otherwise compose leaves a small dark stub where they meet the hall."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## This round'); b=r.index('## Drawn (from')
new='''## This round
- Remark ticket-2026-12-31, done: the outer walls of the three low terraces, at the ends of the north, east and south halls, are pale (F-03). Each was cut out of its hall wall where the ledge meets it, and no line moved. The ledges, the hall walls and the floor are as they were. This also settles F006.
- Remark upper-floor-columns: done in the last run; all nine columns are still there, unchanged.
- Nothing else in the drawing changed.

## From the last run, still holds
- The nine thick columns of the upper floor: four in the north hall, four in the south hall, one in the chamber at (960, 896). The twin chamber at (960, 1280) has only a thinner one in that place, so nothing is drawn there.
- Nobody can drop from the hall ledges (F001, F002), so they get no red arrow.
- `walls.svg` is not in the sandbox, so the columns are drawn new inside the bounds of their traced lines, not copied.

'''
r=r[:a]+new+r[b:]
r=r.rstrip('\n')+'\n- Whether the two columns on each terrace should be pale too. F006 suggested it; the remark names the outer walls only, so they are at full strength. The other maps of the zone are not in the sandbox, so whether they do the same is not checked.\n'
open('out/report.md','w').write(r)
