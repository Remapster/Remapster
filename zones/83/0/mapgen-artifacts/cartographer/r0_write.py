import json
p='out/handoff.json'; h=json.load(open(p))
h+=[
{"id":"memjar-drop","for":["decorator","reviewer"],"applies_to":{"box":[784,1506,852,1536]},
 "text":"The ledge north of Memjar Spring, ledge-tb0479, now runs from wall to wall with no gap, as memjar-north-ledge asks. ledge-122 is part of it and its id is gone. The remark's tries in the game: people get down to the south, not back up. So it is a one-way drop and a place for a red arrow pointing south (E-09)."},
{"id":"stream-bends","for":["decorator","reviewer"],"applies_to":{"box":[556,730,622,1156]},
 "text":"The two streams at the west end of the inlet now go on round a bend, as stream-ends asks: north to y 738 in E-6 (wall-146, wall-147), south to y 1150 in E-9 (wall-148, wall-149). Their far ends are open on purpose. The water should follow the bends and fade out at those ends."},
{"id":"west-gate-ledge-halves","for":["decorator","reviewer"],"applies_to":{"box":[626,900,686,920]},
 "text":"The ledge south of the gate in E-7 has two halves, ledge-152 on the west and ledge-106 on the east. The gap from x 650 to 662 is the ramp, open on purpose: keep it clear."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
i=s.index('## Round r1'); j=s.index('## How it was drawn')
s='''# Vunkerl Inlet [S], map 83/0, round r0 of the regeneration run

## This round
Three remarks, all done with the points they give. Nothing else in the drawing was changed.
- **west-gate-ledge** (Bev): drew the west half of the ledge south of the gate in E-7, ledge-152. It starts on the wall at (627,909), 1 px west of the point in the remark, so that the lines join. ledge-106, the ramp between them and the gate are as before.
- **memjar-north-ledge** (Remy): the ledge north of Memjar Spring is one line from wall to wall, ledge-tb0479. ledge-122 is now part of it. The way there is a one-way drop to the south; the handoff asks the decorator for an arrow.
- **stream-ends** (Bev): both streams go on round their bend, north in E-6 and south in E-9, with open ends. The game map shows both bends. The texture map in this folder that I looked at (trim L0) ends at about x 608, so I could not see the water there myself.

I also compared stops.geojson with the drawing by script. The only stop lines inside the floor with no line near them run round Lake Jaroia and Memjar Spring; those edges are the decorator's.

The rest of this report is from the run of 2026-12-28, whose last change was F003, the mouth of the tunnel behind the closed gate of the eastern fort.

'''+s[j:]
s=s.replace("ledges that end at a ramp, the lake bridge,","ledges that end at a ramp, the lake bridge, the open ends of the two streams,")
open(p,'w').write(s)
