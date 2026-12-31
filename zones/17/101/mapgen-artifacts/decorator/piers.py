P={'north-w':"M960,538 V550 H986 V538",'north-e':"M1062,538 V550 H1088 V538",'south-w':"M960,1254 V1242 H986 V1254",'south-e':"M1062,1254 V1242 H1088 V1254",
'west-n':"M666,832 H678 V858 H666",'west-s':"M666,934 H678 V960 H666",'east-n':"M1382,832 H1370 V858 H1382",'east-s':"M1382,934 H1370 V960 H1382"}
p='out/decor.svg';s=open(p).read()
new=''.join(f'<path id="pier.{n}" class="rm-f-paper rm-s-building" data-layer="landmarks" d="{d}"/>\n' for n,d in P.items())
assert 'pier.' not in s
s=s.replace('</g>\n<g id="bridge"',new+'</g>\n<g id="bridge"');open(p,'w').write(s)
import json
json.dump([
{"id":"rim-piers","for":["cartographer","reviewer"],"text":"Eight large piers stand against the rim, two at the outer end of each platform. Their inner part, about 26 by 12 px, lies over the drawn floor and nobody can walk there. They are drawn as landmarks with paper inside, open towards the rim, which closes them. The rim itself needs no change.","applies_to":{"box":[664,536,1384,1256]}},
{"id":"uneven-steps","for":["reviewer"],"text":"The lowest step of each platform is shifted to one side and the corners of the steps differ. This is so in the texture map and the height map, and is no slip.","applies_to":{"box":[819,691,1229,1101]}},
{"id":"no-drop-arrows","for":["reviewer"],"text":"No red arrow at the two sides of the bridge: people drop up to 2 yalms to the south platform and the steps beside it lead back up (E-09). None at the drop the brief lists at F-6 either: it lies at the uneven corner where nobody walks, and stops.geojson has no drop there.","applies_to":{"box":[737,538,1058,1254]}},
{"id":"no-labels","for":["reviewer"],"text":"The map has no labels: there is no game map, no exit, and neither the brief nor the data names a place in the arena.","applies_to":{"box":[664,536,1384,1664]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Spire of Holla, map 17/101: decorator, round r0

There was no feedback and no finding. The map has no game map, so shapes come from the texture map, the height map and the 3D view.

## Drawn
- The steps of the four platforms, on the front and round the corners, uneven as they are in the game. Each step is about 13 px deep, so one more line lies between each two edges to keep the lines 4 to 7 px apart (F-08).
- The steps from the bridge down to the south platform.
- The eight free columns with their thin wings, and the eight piers against the rim, as landmarks with paper inside.

## Left out
- Water: the data has none.
- Labels: nothing names a place here, and there is no exit.
- Red arrows: the steps lead back up beside the bridge.
- The dark round pattern in the middle: it is only painted on the floor.
- The torn web between the two north columns: people walk through it.
- The outer shell of the tower: nobody gets there (T-06).

## Unsure
- Whether the editors want the round pattern in the middle shown. It is what one notices first on this floor, but it has no edge and no height.
- The sides of the platforms, a drop of 0.75 yalm, have no line. The steps therefore end free at their outer ends.
- If the zone's other arenas or those of the other Spires have the same shape, they need the same drawing (T-07). This folder does not show them.
''')
