import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('labels-off-water','exit-labels-empty')]
R=["reviewer"]
h+=[
{"id":"labels-by-editor","for":R,"text":"Remark labels-balanced gives the place of fourteen labels, and they stand exactly there. Meant by it: Goldsmiths' Guild, Galkan Bridge and Port Bastok on open water, Kulatz Bridge across grid line y=1216, leaders that cross more than one line. It also says that Sororo, Metalworks, Harmodios's Music Shop, Gold Street, West Gate and South Gustaberg stay as they are today, so their leaders are unchanged too.","applies_to":{"box":[100,220,1880,1850]}},
{"id":"firewater-over-fountain","for":R,"text":"Firewater Circle stands over the upper rim of the fountain, in type region. Remark labels-balanced asks for it and puts it before N-03.","applies_to":{"box":[705,980,910,1018]}},
{"id":"residential-one-name","for":R,"text":"The exit exit.residential:zmrc has an empty text by remark labels-balanced: the one name Residential Area east of the yard serves both arrows.","applies_to":{"box":[1228,730,1830,950]}}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
r=[
{"id":"F044","reply":"fixed","text":"The label has left the strip. Remark labels-balanced puts it over the upper rim of the fountain, centre (808,997), one size larger. It now crosses the fountain's rings there; the remark says that is meant and goes before N-03. For that reason I did not take the two lines in the north-east corner.","changed":["place.firewater-circle"]},
{"id":"F050","reply":"refused","text":"What you measured is right: the leader crosses the two ledges and the town wall. But remark labels-balanced, newer than the drawing you reviewed, says Sororo - Scribe and Notary stays as it is today, and goes before N-11. I read that as the leader too. If the editors want only the name kept, your way through the stairs at x 966 to 992 is open.","changed":[]},
{"id":"F051","reply":"refused","text":"The label moved, but not under the grid line. Remark labels-balanced puts its centre at (724,1226), up along the bridge, so that Brunhilde's leader passes below it, and says that it lies across a grid line. At (676,1277) that leader would run through the name.","changed":["place.kulatz-bridge"]},
{"id":"F052","reply":"refused","text":"The leader does lie on y=1216 from x 1484 to 1640. Remark labels-balanced says Harmodios's Music Shop stays as it is today, and I read that as the leader too, so I left it. If the editors want only the name kept, moving that stretch to y 1206 is a small change.","changed":[]}]
json.dump(r,open('out/replies.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 235/0, round r0

Only the labels changed in this run. `decor.svg` is as it was.

## Remarks
- labels-balanced: done. The fourteen labels it lists stand at its positions, with its line breaks, types, arrows and leaders. The six it keeps are untouched. Residential Area is one name for both arrows. In the preview each dot stands clear inside its shape, and Brunhilde's leader passes below Kulatz Bridge.
- auction-counter: done in the last run and unchanged. The counter is a curved bar at x 629 to 642, between the walked floor and the hall behind it.

## Findings
- F044: fixed. Firewater Circle has left the strip and stands over the fountain's upper rim, as the remark asks.
- F051: refused. The remark puts Kulatz Bridge across the grid line.
- F050 and F052: refused. The remark keeps Sororo and Harmodios's Music Shop as they are today.

## Unsure
- F050 and F052 are right about the leaders. I read "stay as they are today" as name and leader. If only the names were meant, both leaders can be mended without moving a name.
- The label and leader checks still list places the remark asks for: names on water, Firewater Circle on the fountain's lines, Kulatz Bridge on the grid line, Goldsmiths' leader over a stair and a ledge end. They also list Brunhilde's leader as crossing Kulatz Bridge, since they measure the turned name by its upright box; in the picture it is clear.
- Port Bastok comes about 2.5 px near the coast line on its left by the check; in the picture the letters are clear.
- The dot of Carmelide's Jewelry is 2.9 px off the room's measured floor, but in the middle of the shop's gold shape.
- The leader of the West Auction House ends on the gold back of the building, not on walked floor.
- The gold of the auction house is smaller than on the game map, for the sake of auction-counter.
- The sea ends in the east near x 1240 with no coast, as on the game map.
""")
