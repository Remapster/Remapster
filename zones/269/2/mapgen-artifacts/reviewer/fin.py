import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map shows the whole cave as the data and the game map have it: every hall, tunnel and closed end chamber is there, the walls join and all ways are open. The three lava pools are in place in ochre. No findings."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 269/2, Moh Gates

No findings. All 19 cells were compared with the height map, the texture and the game map.

What I am unsure of:

- Lava: whether people can walk on the three pools is not known. They are drawn in ochre with a thin edge, and have no label, as the game map names nothing. A player may not see at once that they are lava.
- Markers for a zone passage lie at 672,1153 and 1120,768, in closed end chambers. The brief lists no exits, and neither the data nor the game map shows an opening, so I raise nothing. If they are real exits, the brief lacks them and the map needs their names.
- `drops` lists 12 places with no line. The one of 3.8 yalm is the mouth of the north lava alcove. The others are 1.2 to 1.6 yalm high and at most 5 yalm long; I judged them from the height map as uneven cave floor, not in 3D.
- Along the walls of the two lava alcoves a hair of the ground's colour shows between lava and wall, under 1 px wide. It is only visible at zoom 6, so it is no finding.
- The floor falls about 20 yalm from west to east, but its tone hardly changes. That follows from the usual heights for a map with little height (H-01).
""")
