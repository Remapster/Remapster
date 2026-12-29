import json
c=[("F001","wall-1 is gone; the floor runs on to the hall's wall and the hall reads as one room."),
("F002","The counter is there: a paper band between two rm-s-decoration lines, on the dark band of the texture, drawn as on 70/2, 70/5 and 70/6. Both ends meet the walls."),
("F003","wall-1 is gone; the hall's wall and the corridor's wall still join at (1088,1018)."),
("F004","The counter is there: a paper band between two rm-s-decoration lines, on the dark band of the texture, drawn as on 70/2, 70/5 and 70/6. Both ends meet the walls."),
("F005","The sides of the way out are solid and fade out, as on the other four stable maps."),
("F006","All five passages have solid sides that fade out, as their other ends on 70/1, and are open.")]
json.dump({"format":"remapster-review-delta/1","summary":"All six findings are fixed. The five stable maps now draw the counter and the way out alike, and the five passages look the same on 70/1 and 70/7. Nothing new was found on the changed maps.","new":[],"changes":[dict(id=i,status="fixed",why=w) for i,w in c]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1, zone 70 (Chocobo Circuit)

70/3, 70/4 and 70/7 were looked at again, at the spots of the findings and against the maps they meet. All six findings are fixed; there is no new one.

On 70/7 the south-west end of the lake's water and a short piece of its shore line changed too. It meets no other map, and nothing there needs a finding.

## Still unsure, from r0

- **Dashed or solid.** The corridors have a ceiling of their own. I read E-02 so that this does not count as covered. If the editors see it the other way, 70/1 and 70/7 both have to change, and the ways out of the stable maps with them.
- **Which passage meets which.** `passages.json` has none between 70/1 and 70/7. Five ways on each side and the stairs going up say they belong together; the game's data here does not prove it.
- **The two ways south out of the race halls on 70/1** (854,1325 and 1194,1325) have no counterpart on any map. They may lead to the track by a warp.
- **70/7, the north-west and south-west ends:** the game map leaves its lines open there, the finished map closes them. No other map or exit lies there.
""")
