import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='coast':
        e['text']=("The coast follows the data, also north of (560,1140), where the game map draws land farther west and no sea. Between (838,1700) and (1219,1650) the data has no land, so the line there follows the game map. "
        "wall-62, wall-46 and wall-63 are one unbroken shore from (586,396) round the beach to (1634,1853): the sea lies west and south of it and can go on to the edge of the map. "
        "Both ends are open and taper, because the data has no shore past them: no line is missing there. Past (586,396) to the north and (1634,1853) to the south-east nothing says where the sea stops, so let it fade there, with no hard edge that would read as a shore. "
        "In the south-east the edge of the sea has to follow wall-63 round the headland whose tip is at about (1668,1752). "
        "The dark water in the texture behind the shore, at the four places of the surveyor's sea-bed-under-cliffs, is land: the line runs on the outer foot of the cliffs there. "
        "The game map's label Cascade Edellaine, about (560,455) to (750,540), would lie over wall-62.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
new='''# Misareaux Coast, map 25/0

## This run, round r0 (regeneration ticket, 2026-12-27)
There was no feedback and there were no open findings. The drawing is unchanged.
- The ticket is about the names of the waters and the sea going on to the edge of the map. Both are the decorator's. I looked at whether the coast allows it: it is one unbroken line from (586,396) round the beach to (1634,1853), so the sea can go on west and south of it.
- The surveyor's new note sea-bed-under-cliffs: the coast already runs on the outer foot of the cliffs at all four places, so nothing moved. The rocks in the sky west of the coast were never drawn.
- The handoff coast now says that both ends of the coast are open on purpose, and that the sea should fade there.
- `svgq.py finish` still lists loose ends, four doors with no line and drops. The loose ends and doors are the ramps, tunnels, river and coast ends described below and in the handoffs. I did not go through its 791 drops one by one: the last run found them on the hills that are left out.

Unsure: how the sea should end north of (586,396) and south-east of (1634,1853). The data has no shore there, and the game map draws no sea in the north. I drew no invented line.

# The run of 2026-12-24
'''
t=t.replace('# Misareaux Coast, map 25/0\n',new,1)
open(p,'w').write(t)
