import json
json.dump([{"id":"F001","reply":"fixed","changed":["floor-1","floor-3","floor-4","floor-5","floor-6","floor-7","floor-8","wall-t713c0","wall-ta9ec9","wall-t31f63","wall-t24be8","wall-t6f6c1","wall-t6cfa8","wall-taba87","wall-1","wall-2","wall-3","wall-4"],"text":
"Widened as asked in r1. Every corridor is 18 px wide, the bent one too, and the way past all four passages. All eight chambers are octagons 54 px across. 12 px stay at the doorways in the hall walls: north, east, south and west of the south hall, west of the northeast hall, and door _7m0 between the halves of the south hall. The mouths between chambers and corridors have no narrowing: in 3D there is an arch of about 12 px there as well, but the walkable floor and the game map show none. If the other maps narrow those mouths, tell me."}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='corridor-width': e['text']="The corridors are 18 px wide and the chambers 54 px across on purpose, so that all maps of the zone agree (F001). In 3D the corridor walls stand only about 12.7 px apart, and the outer 3 px on each side lie behind the wall. The doorways in the hall walls are 12 px, so a corridor is a little wider than its opening. The arches between chambers and corridors are not drawn as narrower."; e['applies_to']={"box":[765,833,1243,1247]}
    if e['id']=='floor-ends-at-walls': e['text']="The long stone strips the texture shows outside the two halls are the model running on behind the solid wall. The drawing ends at the hall wall. svgq doors names _7mr as having no line: it is an open passage 12 px wide."
    if e['id']=='passages-not-on-game-map':
        e['text']=e['text'].replace('(801, 860)','(805, 860)').replace('(1216, 1211)','(1216, 1207)')
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 275/12, cartographer, r2

## Findings
- F001 (corridors narrower than on the other maps): fixed as the zone review asked in r1. Corridors are 18 px wide, chambers 54 px across, doorways in the hall walls and door _7m0 12 px. This is wider than the walls people see: in 3D they stand about 12.7 px (8 yalms) apart. The width is chosen so that all maps of the zone agree and come near the game map.

## Drawn
- Two rings of four chambers with their corridors, the northeast hall and the south hall. All floor is laid stone, so all walls are built.
- Four passages with a short way beyond: to 275/11, 275/10, 275/14 and 275/0. At the two in the south hall a short piece of corridor wall is drawn by hand, so that the doorway stays 12 px and the way beyond 18 px.

## Left out on purpose
- Stone strips outside the halls, lamps, rubble, wall brackets and the ledges under the ceiling.
- The brief's passage to 275/0 at (1214, 1202), height -62: it is a wall bracket.

## Different from the game map
- The south hall is divided by a wall with one opening.
- The four passages are open.
- The outer walls of the halls stand out in their middle.

## Unsure
- The arches between chambers and corridors are about 12 px wide in 3D. They are drawn without a narrowing, as on the game map; how the other maps of the zone draw them cannot be seen from here.
- The bulges in the hall walls: the surveyor calls them low stones, the 3D views show the full wall. The slanted sides are simplified by up to about 2 px.
- Door _7mr looks shut in 3D. It is drawn open, as the style guide asks for doors.
- Whether the editors want the four passages open, as this is a [U] zone and the game map closes them.
""")
