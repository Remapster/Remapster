import json
h=json.load(open('out/handoff.json'))
new={
"fissure-notch":{"id":"fissure-shelf","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1000,1188,1016,1204]},
 "text":"The shelf east of the south pit, about 4 yalm below the chamber, is floor now, with the ledge ledge-1 on its chamber side and the pit's rim on the other. Nobody gets back up from it, so it is an island on purpose. stops.geojson has unseen walls along much of its north and south edge, stopping people both ways, and none at its east point: whether people can drop in there is not known, so I ask for no red arrow."},
"rock-stub-hollow":{"id":"rock-stub-hollow","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1000,1172,1018,1190]},
 "text":"The hollow round the rock stub, about 2 yalm deep, has one line along its edge, ledge-ta27d2. The stub in it has none, as the ticket asks. It is an island on purpose. stops.geojson has an unseen wall along its north edge, stopping people both ways, and none along the east and south: whether people can drop in there is not known, so I ask for no red arrow."}}
h=[new.get(e["id"],e) for e in h]
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([
{"id":"F001","reply":"fixed","text":"The east rim of wall-2 now runs from (1003, 1189) to (1001, 1203). The shelf is floor, with the ledge ledge-1 from the rim round the point at (1014, 1196) and back. wall-t8b579 ends on the rim at (1001, 1203), and floor-1 follows the new rim.","changed":["wall-2","ledge-1","wall-t8b579","floor-1"]},
{"id":"F002","reply":"fixed","text":"One natural line, ledge-ta27d2, runs along the hollow's edge from the pit's rim at (1002, 1179) round to (1003, 1189), and none round the stub. The heights confirm the steps of about 2 yalm. It can be told apart from the pit's rim in the preview. walls.svg is not in this folder, so I drew the line from the height map and the texture map and took the id from the finding.","changed":["ledge-ta27d2","wall-2","floor-1"]}
],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Ghoyu's Reverie (129/8), round r0 of the regeneration ticket

## Done
- **ticket-2026-12-31, F001**: the brown pit ends at the east rim, (1003, 1189) to (1001, 1203). The shelf east of it is floor, with a ledge on its other sides.
- **ticket-2026-12-31, F002**: the hollow round the rock stub has one natural line along its edge. The stub has none.
- The rest of the drawing is as it was. F003 (the tone step in the tunnel) is for compose.

## Left out on purpose
- The rock pillars in the fissures, the rock stub, the boulders (the one level 1 piece), and small bumps and stones in the floor.
- A thin sill at door _3lk.

## Checks
- `lint`: nothing found.
- `reach`: all eight ways are drawn. Its two islands are the shelf and the hollow, both meant.
- `doors`: names _3lk, as before. The tunnel is narrower than the box of the door; the way is open.
- `drops`: 7 beside walked floor have no line, the tallest 3 yalm. Four are the boulders. The other three are 1.1 to 1.2 yalm high and 1 to 2 yalm long; I did not look at them one by one.

## Unsure
- Whether people can drop onto the shelf or into the hollow. The data has unseen walls along parts of both edges only. No red arrow is asked for.
- walls.svg was not in the folder. The hollow's line comes from the height map and the texture map, not from the traced line.
- Both shapes are small, about 11 px across, and the game map shows neither.
- The fissures are larger and stronger here than the crack lines of the game map.
- The pieces past the passages run straight on for 32 px; the other maps were not compared in plan.
""")
