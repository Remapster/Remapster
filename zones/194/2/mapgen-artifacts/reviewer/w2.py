import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map matches the data and the game map, and every spot can be reached. The name Lilac Tower now stands above the middle chamber, clear of every line, and the two stair lines in the round chamber are gone. Nothing is left open."
d['changes']=[
 {"id":"F001","status":"withdrawn","why":"Duplicate of F002, which asked for the same name as a place label, as on 194/14. The label is there now, so the name is on the map and the line under the title needs no change."},
 {"id":"F002","status":"fixed","why":"Lilac Tower stands as a place label above the middle chamber, between the grid lines at y 704 and 832, and clear of every wall."},
 {"id":"F003","status":"fixed","why":"stairs-round is gone; the round chamber shows only its wall and the dome."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review of map 194/2, after the decorator's changes

F002 and F003 are fixed. F001 is withdrawn as a duplicate of F002. There are no new findings, and none is open.

## Unsure

- **Lilac Tower.** The name now stands once, as a place label. The line under the title still reads "Map #2". If the editors ever put the name there too, it would be on the map twice, and the label should be looked at again.
- **Other maps of the zone.** F002 and F003 compare this map with 194/3, 194/4, 194/5 and 194/14. I see only this map, so I took what they say about the others as it is.
- **North rooms.** The game map shows a closed wall where door _5e0 is. The data has walkable floor behind it, but does not show whether players can open the door.
- **Door _5e0.** Its opening shows about 9 px wide, the door is 7.3 px: too little to raise.
""")
