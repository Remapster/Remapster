import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='open-shafts': e['text']="The brown shapes in the two long halls and in the six ring rooms (one in each tower, one in the main building) are open shafts, marked as pits. The ground lies 16 yalms down and the views of maps 0, 1 and 3 show no floor there. In the shaft of the main building a ramp leads from the south rim up to a round platform; both are floor."
    if e['id']=='central-structure': e['text']="A tall structure stands on the round platform at (1024, 1088), with three legs over the shaft. The platform is floor, 1.75 yalms up, and people reach it by the ramp from the south, about x 1020 to 1028. A ring drawn there needs to be open at its south side."
h=[e for e in h if e['id']!='hexagon-ramps']
h.append({"id":"hexagon-ramps","for":["decorator","reviewer"],"text":"In each of the ten hexagons at the tower ends a ramp rises from the corridor to a ring platform at 2.7 yalms, while the floor beside it falls to about -1.8. The two short lines are the drops at the sides of the ramp. They begin about 5 px further in than the drop itself, because compose joins a line to a wall within 6 px, and that would shut the way to the floor beside the ramp. The edge of the platform is a drop too; it has no line of mine, as the ring stands on it.","applies_to":{"box":[873,556,907,596]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
L=[f'ledge-{i}' for i in range(125,145)]
json.dump([
{"id":"F001","reply":"fixed","text":"You are right, I misread the walkable data. The pit outline now runs up both sides of the ramp (x 1020 and 1028) and round the platform, and both are floor, open to the ring room at the south rim. The other shafts are as they were. The handoff open-shafts is corrected.","changed":["wall-148","floor-6"]},
{"id":"F003","reply":"partly","text":"Each of the ten hexagons has a line along both sides of its ramp, from the ring outward, open to the corridor. The lines are 6 px long and end about 5 px short of where the drop begins (x 901 in place of 906 in the west hexagon of the north tower). At full length compose joined them to the corridor's walls, as it does with any gap up to 6 px, and that shut the way to the floor beside the ramp.","changed":L},
{"id":"F004","reply":"refused","text":"I tried it and cannot do it with mg tone. Set to -6, 0 and 6 it answers that the scale is at least 120 yalms from lowest to highest and 30 on each side of the main floor, and uses -60, 0 and 60. The closest setting for the low floor that keeps the main floor at 0 is -30, 0 and 90; at the points I compared on the main building it changed no colour. So I took the heights out again. A stronger tone needs another minimum in mapgen, which is for the coordinator or the editors. Without one, the ledges are what shows the storeys.","changed":[]}
],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("cartographer, round r0","cartographer, rounds r0 and r1").replace("There was no feedback and there were no findings, so there is no `replies.json`.","""There is no feedback on this map.

## Round r1
- **F001, fixed:** the ramp and the round platform in the central shaft are floor now, and the pit runs round them.
- **F003, partly:** the ramps in the ten hexagons have a line on each side. The lines stop about 5 px short of where the drop begins; longer ones were joined to the walls by compose and shut the floor beside the ramp.
- **F004, refused:** `mg tone` does not take a range under 120 yalms. The closest setting changed no colour at the points I compared, so no heights are set.""")
i=r.index("- **Hexagons at the ends"); j=r.index("- **Shafts as pits")
r=r[:i]+"- **Hexagons at the ends of the towers.** The ring platform stands about 4.5 yalms over the lowest floor round it. Its edge has no ledge, only the sides of the ramp have.\n"+r[j:]
r=r.replace("The views of maps 0, 1 and 3 were empty there.","The views of maps 0, 1 and 3 were empty under the long hall I looked at.")
open('out/report.md','w').write(r)
