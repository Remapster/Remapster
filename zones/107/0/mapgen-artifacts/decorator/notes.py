import json
p='out/handoff.json';h=[e for e in json.load(open(p)) if e['id'] not in('fumaroles-dry','fumarole-ponds-filled','coast-drops')]
h.insert(1,{"applies_to":{"box":[574,960,740,1160]},"for":["reviewer","cartographer"],"id":"fumarole-ponds-filled","text":"The 14 hollows of The Fumaroles are ponds, as hollows-with-water asks (W-12): each is filled right up to its line with rm-f-pond (water.fumarole-1 to -14). The line in walls is their edge, so they have no second one. The rocks beside them stay plain. The texture, the 3D view and the game map do not show this water; the floor data does. This takes back the older note fumaroles-dry."})
h.append({"applies_to":{"box":[1488,975,1565,1108]},"for":["reviewer"],"id":"coast-drops","text":"stops.geojson has 53 drops along the east coast, all from the bank down towards the sea. They have no red arrow: the drawing has no floor below them, only the sea."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, 107/0 South Gustaberg, r0

A run for a regeneration ticket: the cartographer's feedback changed. There were no findings.

- **hollows-with-water** (the cartographer's remark, handed on to me): the 14 hollows of The Fumaroles are now ponds, filled in the pond colour up to their lines. The rocks beside them stay plain. The older note that called them dry is taken back.
- **lighthouse-broad-base**: done in the last run, checked again, unchanged. The tower stands on its wider base, and the arch with its steps is in sight.
- **vomp-hill-region-type**: done in the last run, checked again, unchanged. The middle of the name is at (1278, 940), 1 px above the place given, to clear the grid line at y 960.
- **banner-bastok**: done in the last run, checked again, unchanged. It stands at (1409, 323) in its full size.
- **Abyssea - Altepa**: this name at the Cavernous Maw came with the files, placed by mg. It is clear of all lines and stays there.

All else is as it was.

## Unsure

- The smallest ponds are only some 6 px wide inside their lines, so their colour is hard to see on the whole map.
- The drops along the east coast have no red arrow, as only the sea lies below them.
- The banner reaches about 140 px further east than the free paper the remark names. At full size it fits no nearer to the gates.
- The tower and its base hide part of the chamber and its walls; decor-check lists that, and it is meant.
- The ways to North Gustaberg bend west where they end; their arrows point north, as on the game map.
- The wooden sheds are left out: the game map does not draw them, and they are very small.
''')
