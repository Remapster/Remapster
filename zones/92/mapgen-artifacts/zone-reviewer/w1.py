import json
d={"format":"remapster-review-delta/1",
"summary":"Nothing changed on either map since r0. The four stairways between 92/1 and 92/15 meet and are open on both, and names, walls and level of detail are of one hand. The one open finding, the wall at the west tunnels' east end, is accepted: the map is an alternate and that exit is gone here.",
"new":[],
"changes":[{"id":"F001","status":"accepted","why":"The wall across x=1088 is still there, and it is right. The cartographer and the map's reviewer both report from the brief, which I do not have, that 92/15 is an alternate and that this exit is listed as gone (row 5, H-7). So E-01 closes the way at the gate and E-11 draws nothing behind it. The gate is in the 3D view at that place, and doors.md does not list it. The difference from the game map is meant. Open it again if somebody knows from the game that the gate opens."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 92 (Beadeaux [S])

Neither map changed since r0. I looked again at the spot of F001 on 92/15 and accepted the finding; there is no new one. Nothing is open.

## Unsure

- **The gate at (1088, 928) on 92/15 (F001).** The wall stays because the brief lists this exit as gone and the map is an alternate. I have that from the replies; the brief is not in my folder. No data says outright that the gate never opens. Somebody who knows the game could settle it: if it opens, the wall across goes and a short fading floor follows.
- **The west tunnels of 92/15 have no walkable floor in the data.** `walkable.geojson` and `zone.webp` have only the east and south tunnels, though `passages.json` joins both west stairways to 92/15 and the game map draws the tunnels. I saw nothing that blocks them in the 3D views I took near the stairs, so I took it for a gap in the data and raised nothing. As the map is an alternate, it matters: if players cannot get in here, E-11 would leave these tunnels out. An editor who knows the zone could say.
- **The two open ends at (1504, 960) and (1567, 960) on 92/15** lead through doors to floor that `passages.json` calls map 0. `round.json` lists no such map. I took it as floor the game gives no map (F-04).
""")
