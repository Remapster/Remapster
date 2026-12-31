import math,json
# regular 32-gon of stops.geojson: centre 1024,1024, radius 480
p=[(round(1024+480*math.sin(math.radians(i*11.25))),round(1024-480*math.cos(math.radians(i*11.25)))) for i in range(32)]
d="M"+" L".join(f"{x},{y}" for x,y in p)+" Z"
s=open('out/drawing.svg').read()
assert 'id="arena"' not in s
g=f'''<g id="arena" data-name="Arena">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{d}"/>
<path id="wall-1" class="rm-s-wall_built" data-layer="walls" d="{d}"/>
</g>
'''
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
box=[540,540,1508,1508]
json.dump([
{"id":"arena-rim","meant":true,"for":["decorator","reviewer"],"applies_to":{"box":box},"text":"The rim is the unseen wall of stops.geojson: a regular ring of 32 sides, centre 1024,1024, radius 480 px (40 yalm). The notches along the edge of walkable.geojson are left out on purpose: the unseen wall runs straight past them. No exit in the data, so the rim is closed all round (T-06)."},
{"id":"arena-ground","for":["reviewer","editor"],"applies_to":{"box":box},"text":"Laid or natural floor is a guess: the game's data draws nothing on the arena, only unseen collision floor. It is drawn as built because the rim is a regular ring of straight sides. If the game shows rock or bare ground there, floor and rim change to the natural classes."},
{"id":"backdrop-left-out","for":["decorator","reviewer"],"text":"All 24 traced wall lines are left out on purpose. They lie on scenery nobody reaches: floating rocks round the arena and the city far below in the north-west. The flat floor at height 0 outside the rim is out of reach behind the unseen wall and is left out too. With no game map to show any scenery, nothing is drawn round the arena (T-06)."}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 255/101, round r0

There were no remarks and no findings.

- **Drawn:** one flat arena, its floor on level 0 and its closed rim. The rim follows the unseen wall in `stops.geojson`, a regular ring of 32 sides with a radius of 40 yalms round 1024,1024.
- **Left out on purpose:** the notches in the edge of the walkable floor, as the unseen wall runs straight past them; all 24 traced wall lines, which lie on floating rocks and the city far below; the flat floor outside the rim, which nobody reaches.
- **Exits:** the data has none, so the rim has no opening.

## Unsure

- Laid or natural floor: the data draws nothing on the arena, so no picture shows its ground. I chose the built classes for its regular shape. A look in the game would settle it.
- There is no game map to compare with, so whether players would expect any scenery round the arena is not known.
''')
