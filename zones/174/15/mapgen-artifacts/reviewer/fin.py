import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the whole tunnel with true shapes: walls are closed all round, every way is open, and the passage to map 174/2 is open and fades out. The blind holes, the level 1 rock tops and the missing decor are left out for good reasons. One blemish: the floor has a single tone although it climbs about 40 yalm."
d['coverage']['F-10']="lowest chamber closed all round, straight across the mouths of the blind holes, as on the game map; the traced lines outside it belong to those holes and are rightly not drawn"
d['new']=[{"role":"cartographer","cell":"F-5/c3","box":[750,640,1005,755],"ids":["floor-1"],"severity":"low","category":"design",
"title":"The climb to the north-west passage has no height tone",
"text":"H-01 and H-02 ask for higher floor lighter and lower floor darker, a long ramp going from shade to shade. Here the way climbs from -19 yalm at (1024, 755) over -9 at (940, 706) and 4 at (800, 696) to 9 at (768, 650), and the lowest chamber in F-10 and G-10 lies at -30, but away from the walls the finished map has the same colour, #eac883, at all of these spots. mg tone shows the main floor at -20.07 and the ends at -80.07 and 39.93, far outside the map's own heights of -30.5 to 11.7. Right would be: the way gets lighter in steps up to the passage, and the lowest chamber is a little darker than the main floor. Try mg tone with the lowest near -30 and the highest near 10, the main floor as it is. If the tone still does not change, say so in a handoff: then it is for compose. Also in: G-5, G-6, H-5, H-6, F-10, G-10."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 174/15 (Kuftal Tunnel)

All 22 cells looked at. One new finding, low: the floor has one tone although it climbs about 40 yalm.

## What I am unsure of

- **The tone.** mapgen's smallest range from lowest to highest is 120 yalm, and this map has about 42, so the plain floor may be what the editors want for a map with little height. But the steps `mg tone` lists are 15 yalm, and the passage lies 29 yalm over the main floor, so I expected at least one lighter step there. I could not tell whether the cause is the setting or compose.
- **The west side of the slope (G-9/b4, G-10/a1).** Its rock rib has steps of 1.1 to 1.4 yalm with no line, while the shelves on the east side, 1.1 to 1.9 yalm where I measured, have one. The rib is walked floor and the steps are short, so I raised nothing. The game map draws its wall about 15 px farther in there, round the rib.
- **The two ledges (ledge-tbd88e, ledge-1).** lint calls their north ends loose. They end where the shelf meets the slope, so I take them as right. The game map draws neither.

## Checks

reach and doors are clean, and there are no labels, leaders or decor to check. The drops with no line are short rock faces at the foot of the walls, the rib named above, or lie in the blind holes that are left out.
""")
