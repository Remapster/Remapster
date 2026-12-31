import json
r='out/'
d=json.load(open(r+'review-delta.json'))
d['summary']="A single closed arena: laid stone round grass, a straight rim and 16 pillar bases with their shafts, all at the places the data gives. Every rim piece meets its bases, there is no exit and so no opening, and nothing is invented round it. No faults found."
json.dump(d,open(r+'review-delta.json','w'),indent=1)
open(r+'report.md','w').write("""# Review r0, map 292/108 (Reisenjima Henge)

No findings. All 89 cells were looked at.

## Routes

The map has no exit, passage or named place, so the walk starts on its only floor.

- From the middle (H-8) to the rim, north (H-3), east (M-8), south (H-13) and west (C-8): open floor all the way. The edge between grass and laid stone has no line and reads as a change of ground; the data has a step of about a quarter yalm at the slabs. Nothing raised.
- Once round the rim, from H-3 by L-5, M-8, K-12, H-13, D-11, C-8 and E-4 back to H-3: closed all round, no gap at any of the 16 pillar bases. Nothing raised.

## Checked

- `svgq.py finish`: lint, reach and doors are OK. The island that reach names is the closed arena itself. The drops it lists beside the walked floor lie at the two shrubs and the grass tuft, so they are no ledges. The others are the slab ends outside the rim, where nobody walks.
- The bases of the two broken pillars (C-9, K-12) are closed like the other 14. Their tops are about 1 yalm over the floor, so bare paper inside is right (F-05).
- Water and the foot of the platform lie about 20 yalm below, outside the rim. Leaving them out follows T-06.

## Unsure

- There is no game map, so nothing shows which scenery it would draw. The top stones overhead and the plants are left out for that reason.
- The number under the title, "Map #8", comes from `zone.json`. It was not checked against the zone's other maps, as only this map is in the folder.
""")
