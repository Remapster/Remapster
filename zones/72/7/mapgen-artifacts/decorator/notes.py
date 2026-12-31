import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='drop-arrow-anchor']
h[:0]=[
 {"id":"no-arrow-at-hall-ledge","for":["reviewer","cartographer"],"applies_to":{"box":[900,958,968,1090]},
  "text":"The ledge in the hall has no red arrow on purpose (no-drop-low-hall): an unseen wall stops people there, in the game and in stops.geojson. The cartographer's hall-ledge note still says an arrow may fit; that no longer holds. The ledge line stays, without a gap."},
 {"id":"platform-size","for":["reviewer"],"applies_to":{"box":[941,1010,996,1080]},
  "text":"The two teleporter platforms are the stencil teleporter-aht-urhgan at 20 px, smaller than its own 24 px, on purpose (platform-stencil). The pale blue disc is the stencil's own, no water."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator, map 72/7, round r0 of the regeneration

## Remarks
- no-drop-low-hall: done. The arrow drop-court was already gone from the files I got; I drew no other. The ledge line is whole. The old handoff entry about the arrow is taken out.
- platform-stencil: done. Both platforms are the stencil `teleporter-aht-urhgan`, upright, 20 px square, with their middles at (982, 1066) and (955, 1024). The four old shapes (basin-*) are gone. The new ids are platform-south and platform-terrace.

There were no open findings. The stairs, the exit label and its arrow are as before.

## On the map
- The two teleporter platforms. The game map does not show them; the data does.
- The flight of steps in the corridor, x 1079 to 1099: five lines, fewer than the real steps.
- The exit label "Caedarva Mire" with its arrow, on one line instead of the game map's two, between two grid lines.

## Left out
- The flat floor patterns, the view outside the arcade, and the two trap doors, which lie off this map.

## Unsure
- At 20 px the corner pillars of the platforms are small and run together with the outline at normal size. The disc reads well.
- The exit's arrow lies along the grid line at y 960, because the exit does.
''')
