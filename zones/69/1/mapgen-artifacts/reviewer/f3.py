import json
p='out/review-delta.json'; d=json.load(open(p))
d['new']=[]
d['summary']="The four rock steps are now closed ledges from wall to wall, each with a red arrow that points down the drop, as the zone review asked. All passages stay drawn and open at the edge of the map, and no finding is left."
d['changes']=[
{"id":"F002","status":"fixed","why":"ledge-1, ledge-3, ledge-5 and ledge-7 each run as one line from wall to wall and meet both walls; the gaps and the four short pieces are gone. The heights I measured in the first review show the full step along the tunnel and hall widths, so closed is right."},
{"id":"F003","status":"fixed","why":"Each ledge has one arrow in the small size, from high to low by the heights: west in the west hall, north in the east hall, east at x 983, west at x 1193. The tails lie on the high side, the heads on the low side, clear of walls and pillars. The small size in the halls is fine: a full one would run into the pillar and the end wall."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 69/1, after the zone review

F002 and F003 are fixed: four closed ledges, four red arrows, all pointing down the drop. No new finding, none open.

Unsure of:
- That nobody can climb the four steps from the low side is not proven. It rests on the heights (3 to 4 yalms within about 2 to 3 yalms of ground) and on the other maps of the zone, as the zone review reports them; I see only this map. The walkable floor of the data runs over all four. An editor who knows the zone could confirm it.
- If they are one way, nobody gets from this map to 69/2 by the passage at (1209, 1119); the one at (1152, 992) stays open both ways.

Judged and fine:
- Door _1x3 is flagged as walled through, but its box only reaches over the tunnel's two sides; the way is open.
- The drops still listed without a line are 2.3 yalms at most, at the foot of walls, on the flanks of the steps or on uneven ground.
""")
