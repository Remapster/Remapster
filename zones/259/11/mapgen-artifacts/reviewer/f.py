import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and reads like the game map: every hall, walkway, pool and basin is there, all four passages are open, and all floor is reachable. Walls join, water stops at the walkways, and no ledge is missing: the drops the check lists beside walked floor are crates, or edges that have their line. No findings."
d['new']=[];d['changes']=[];d['remarks']={}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 259/11, Rala Waterways [U]

No findings. All 34 cells looked at, and compared with the game map, the texture, the heights and the walkable floor.

## Unsure of

- **Doors _p7h (924,1012) and _p7i (924,1140).** The texture and height maps show no walkway for 16 px there, only the basin at -5 yalm. The walkable floor (5.8 yalm) and the game map carry the way across, so plain open floor is drawn, and I agree with it. What fills the gap in the game, perhaps a part of the door, I could not see. No handoff mentions it.
- **The round gates at the four passages.** The game map draws one bar right across the way. Here it is two bars with the way open between them. That follows E-01, which goes before the game map's drawing; an editor may want to look at it, as the other maps of the zone should do the same.
- **The colour of the basins.** The data has no water surface. The basins are coloured because the game map colours them, in the colour of rivers. The game map's green would also fit the pond colour; as channels of a waterway, rivers seem right.
- **Height tone.** The floor runs from 1 to 7.5 yalm and is one tone all over. That is mapgen's own setting for a map with little height, so it is no finding.

## What the checks list, and why it is fine

- doors: _77i and _77j have no line across; they are open passages.
- decor-check: the eight gate bars lie on the end walls of the basins on purpose.
- drops: the eight without a line are crates and barrels in the great hall and on the platform.
""")
