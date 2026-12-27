import re,json
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<path id="stair-upper-(8|9|10)"[^>]*/>\n','',s)
open(p,'w').write(s)
json.dump([
{"id":"upper-stairs-fade","for":["reviewer"],"text":"The upper flight climbs on west to x 1096. compose fades the walls there but not the treads, so the last tread stands at x 1116, where the walls start to fade.","applies_to":{"box":[1096,856,1150,872]}},
{"id":"exit-arrow-west","for":["reviewer"],"text":"The arrow of exit z5c4 points west, as on the game map and as the way runs. The data gives its direction as east (0 degrees).","applies_to":{"feature":"z5c4"}},
{"id":"small-landmarks","for":["reviewer"],"text":"The dots on the six platforms are the magic devices, and the double ring in the round chamber is the stone dome. The game map draws neither; they come from the texture and the height map. The six small devices round the dome are left out, too small at this scale.","applies_to":{"box":[912,984,1200,1270]}},
{"id":"lily-tower","for":["reviewer"],"text":"The game map prints ~Lily Tower~ under its title banner, at about (1031, 378). It is not in labels.json: it reads as the second line of the title, which mapgen adds. The preview shows neither. If it is wanted as a label, say so.","applies_to":{"box":[870,350,1190,405]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, 192/1, round r0

No findings and no feedback were open.

- **Water**: none on this map.
- **Stairs**: two long flights at the entrance, and two treads at each of the six platforms.
- **Landmarks and decorations**: the stone dome in the round chamber as a double ring, and a dot for the magic device on each platform. The game map draws none of these.
- **Labels**: East Sarutabaruta, on two lines where the game map prints it, with its arrow pointing west.

## Unsure

- "~Lily Tower~", printed under the title of the game map, is not a label here. I took it for a part of the title. The preview shows no title, so I could not check that it is added.
- The treads of the upper flight cannot fade with the way: compose fades only the floor and walls. They stop at x 1116, where the walls start to fade, though the stairs go on.
- The dots and short treads on the platforms are very small at this scale.
''')
