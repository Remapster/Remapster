import re
p='out/decor.svg';s=open(p).read()
for i,l,r,e,c in [(2,1007,1041,1168,1161),(3,1007,1041,1171,1166),(4,1007,1041,1175,1171)]:
    s,n=re.subn(rf'(id="stair-south-{i}"[^>]* d=")[^"]*',rf'\g<1>M{l},{e} Q1024,{2*c-e} {r},{e}',s);assert n==1
open(p,'w').write(s)
import json
h=json.load(open('out/handoff.json'))
h[0]['text']="The faint scalloped outline of the tower is drawn from the game map, as a thin line at half opacity: nobody reaches it and the data has no geometry for it. It is centred on the tower, (1024, 1024), as on the other maps of the zone (F003), so it lies 11 px east and 8 px south of the line on the lined-up game map."
h[0]['applies_to']['box']=[491,491,1557,1557]
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([
{"id":"F001","reply":"fixed","text":"Sixth Floor has the type place and is centred at x 1024, still at the height where the game map prints it.","changed":["sixth-floor"]},
{"id":"F003","reply":"fixed","text":"Moved 11 px east and 8 px south; its centre is now (1024, 1024). The old place was that of the lined-up game map, whose outline is itself off the tower's centre; the handoff says so.","changed":["tower-outline"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator's report, map 157/6, round r1

## Findings
- **F001**, fixed: "Sixth Floor" is now a `place` label, centred at x 1024.
- **F003**, fixed: the tower outline moved 11 px east and 8 px south, so its centre is (1024, 1024).

## Changed because the drawing changed
- The doorway at the south passage is now 34 px wide. Treads 2 to 4 of the flight run from side to side of it again.

## As before
- The south flight has 12 bowed treads, and each of the three warp platforms has four.
- The map has no water, no gold buildings and no exits. The passage has no label (E-04).

## Unsure of
- The outline now lies 11 px east and 8 px south of the one on the lined-up game map. The data has no geometry for it; its place comes from the hall's centre and the other maps of the zone.
- The honeycomb discs in the north, west and east rooms are left out, as on the game map.
''')
