import json
json.dump([{"id":"F001","reply":"fixed","text":"floor-3 now ends open on the bend, facing south, with the middle of its end at (852, 1414); the part east of there is gone. It runs 34 px past the zone line. In the preview both sides fade out there and nothing lies across the end. The arrow is the decorator's: it can carry on from (852, 1414).","changed":["floor-3"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, map 54/2, round r0 (regeneration ticket)

The drawing of 2026-12-27 stays, with these changes only.

## Remarks and findings

- **neck-steps** (Remy): done. ledge-14 in H-9 and ledge-15 in H-10 run from wall to wall through the points of the remark. The height map shows both steps. wall-tfc3ff and the floor got a point at (961, 1297), so that ledge-15 ends on the wall.
- **F001**: fixed. The way past the exit to Talacca Cove (floor-3) ends open on the bend at about (852, 1414), facing south. The part that curled back east is gone.

## What follows from the ledges

- People can only drop at both: in H-9 from north to south, in H-10 from east to west. So the way from the loop in the north to the south-west goes one way on foot. The handoff asks the decorator for a red arrow at each.
- The ground between the two ledges has no open way in or out in the drawing. That is meant, and the handoff says so.

## Left as it was

- The drops check still lists 43 short drops with no line, 5 of them over 4 yalms. I did not look at each again: the last run left out boulders and rough ground on purpose, and no remark or open finding names them.
- The two islets nobody can reach, the closed shores and the rocks are unchanged.

## Unsure

- H-9: just south of ledge-14, at about (1056-1072, 1192-1199), the height map shows a second step of about 2.3 yalms round a low rock. The remark does not name it and people can walk round it in the data, so it has no line. A try in the game would settle it.
- The end of the way to Talacca Cove: the game map fades at about y 1398. The drawing goes on to y 1414, to reach the 32 px of E-02.
""")
