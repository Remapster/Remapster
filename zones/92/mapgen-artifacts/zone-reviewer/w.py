import json
d={"format":"remapster-review-delta/1",
"summary":"The two maps fit together: all four stairways between 92/1 and 92/15 meet at the same place, are open on both, and only a strip at each is on both maps. Names, wall style and level of detail are of one hand. One way on 92/15 is closed by a wall where the game map and the geometry carry it on.",
"new":[{"map":"92/15","role":"cartographer","cell":"H-7/d4","box":[1036,914,1124,942],"ids":["wall-2","wall-1","floor-1"],
"severity":"medium","category":"wrong","title":"wall-2 closes the west tunnels' east end, where the tunnel goes on",
"text":"wall-2 turns down at x=1088 and shuts the tunnel, so it reads as a dead end in rock. The game map draws it open there: its sides run on to about x=1100 and the floor fades out by about x=1115. In 3D (mg view 92 15 --at 1080,928 --yaw 90 --height -24 --of zone) a barred gate with a keyhole stands at x=1088, and the same tunnel goes on behind it, bends south near x=1180 and reaches a chamber at about (1181, 993). No map of the zone draws that part, and the game map does not either, so it need not be drawn. Right looks like the other open ends of this map (E-01, E-02, E-03): wall-2 ends at (1088, 922) without the piece across to (1088, 934), and a short piece of floor in context runs on from x=1088 to about x=1120, between y=922 and y=934, for compose to fade. A gate that opens by a key is an opening (R-07). If your brief says this gate is closed for good in this zone, as on an alternate (E-11), say so in your reply: then the wall is right."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 92 (Beadeaux [S])

Looked at: 92/1 and 92/15, whole beside the game map; the four stairways between them from both sides; the open ends of 92/15 in 3D.

One finding, for the cartographer of 92/15: a wall closes the west tunnels' east end at (1088, 928), where the game map draws it open and the tunnel goes on behind a gate.

## Unsure

- **The gate at (1088, 928).** I see a barred gate with a keyhole, but not whether players can open it in this zone. It is not in `doors.md`. If it is closed for good and the map counts as an alternate, the wall is right and the finding falls.
- **The west tunnels have no walkable floor in the data.** `walkable.geojson` of 92/15 and `zone.webp` have only the east and south tunnels. `passages.json` still joins both west stairways to 92/15, the game map draws these tunnels, and I saw nothing that blocks them in the 3D views I took near the stairs. I took it for a gap in the data and raised nothing. If players really cannot get in, their lines should be paler (F-03), or the part left out on an alternate (E-11).
- **The chamber behind the gate**, at about (1181, 993), is on no map. The game map does not show it, so I asked only for the open end.
- **The two open ends at (1504, 960) and (1567, 960)** lead through doors to floor that `passages.json` calls map 0. No such map is among the finished ones, nor listed as unfinished. I took it as floor the game gives no map (F-04).
- **The green of the game map on 92/1** is brown mud in the texture, and people walk on it. It is drawn as low ground, not water. I agree with that.
""")
