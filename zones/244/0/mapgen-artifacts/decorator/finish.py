import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='artisan-bridge-type']
h[:0]=[
{"id":"artisan-bridge-type","for":["reviewer"],"applies_to":{"box":[836,904,972,1101]},"text":"Artisan Bridge now has the type place at full size, turned 60 degrees along the street, 4 px from where the game map prints it (N-03). svgq labels reports that it crosses wall-ted94b and wall-t14852: that is the corner of its text box, not the letters. Measured on the preview, the nearest letters stay about 2.1 px off the drawn edge of wall-t14852 and 2.4 px off that of wall-ted94b (3.6 and 3.9 px from their middle lines). That is a little under the 3 px of N-06 if it is counted from the drawn edge; no position near the print gives this size clearly more. The next type down, region, has about 4 px of room north of the piers, at (875,957), turned 56 degrees. A slanted name of this length cannot stay between two grid lines."},
{"id":"shields-dot-off-floor","for":["reviewer"],"applies_to":{"box":[1035,1045,1115,1135]},"text":"The dot of Durable Shields stands at (1080,1110), as remark shields-dot asks. svgq leaders reports it 9.9 px off room 444's data floor: it is in the part behind the counter, which the floor data leaves out. It is inside the gold shop, about 15 px from the nearest wall. N-11 also says that a shop's leader ends on the room's floor; (1071,1077) would be on it, about 20 px from every wall."}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F006","reply":"fixed","text":"plaza-pillar is taken out. The block wall-6 stands as a plain square with paper inside.","changed":["plaza-pillar"]},
{"id":"F007","reply":"fixed","text":"plaza-plinth has no fill any more, so the street floor shows inside. Its outline is where it was.","changed":["plaza-plinth"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Upper Jeuno 244/0, decorator, round r0

## The ticket (N-03)
- Artisan Bridge had the type door. It now has the type place, the full size for a street, turned 60 degrees along the street, 4 px from where the game map prints it. No letter touches a line. It passes between the two piers, as on the game map.

## Remarks
- viette-leader-corner: done. The middle of the name is at y 768, its left edge still at x 1278, the bend at (1228,768). The leader now passes the corner of the gold hall at about 8 px; before it was 2 px.
- stables-dot: done. The dot is at (920,874), the bend at (1200,681), the name where it was.
- temple-dot: done. The dot is at (1000,1220), about 16 px from the roof's middle line and from the south-west eave.
- shields-dot: done. The dot is at (1080,1110), about 15 px from the nearest wall. See Unsure.

## Findings
- F006: fixed. The circle in the plaza's pillar is gone.
- F007: fixed. The plinth is an outline only, with the floor inside.
- F002 and F003 are kept: Chocobo Stables stands east of the street on open paper, and all seven shop names have the type building.

Everything else is as in the last run. No water: the map has none.

## Unsure
- Artisan Bridge: the letters nearest the piers are about 2.1 and 2.4 px off the drawn lines, a little under the 3 px of N-06. svgq labels reports two walls crossed, because it tests the whole text box. The type region would have more room, but N-03 asks for the largest type that crosses no wall.
- Durable Shields: the dot is behind the shop's counter, about 10 px off the floor in the data, while N-11 wants a leader to end on the room's floor. I followed the remark.
- Chocobo Stables: the leader crosses two lines, its own room's outline and the street's edge. The remark says it cannot avoid that.
- The steps at the shop doors (steps-door-*) stand on the street before gold buildings. R-06 shows no stairs of a gold building; I took these as stairs of the street.
- The game map prints the Temple of the Goddess in italics; the label format has none for a building.
''')
