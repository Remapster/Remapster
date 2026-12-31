import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A round arena with three pillars in its rim, a low platform, and a corridor with six arches and two short flights that leads north-east to Ru'Aun Gardens. Walls, stairs and platform match the height and texture maps, the only opening is the exit, and the way reads at a glance. No findings."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 180/105, La'Loff Amphitheater

No findings. All 36 cells were looked at beside the height and texture maps. lint, reach, doors, drops, labels, leaders and decor-check report nothing.

## Routes

- Ru'Aun Gardens (L-3) to the arena (F-11), by K-4, J-5, J-6, I-7, H-8, G-9, G-10: open all the way, the arches narrow it but do not close it. The two flights in J-6 and I-6 read as stairs. Nothing raised.
- Arena (F-11) round the platform, by E-10, D-11, E-12, F-13, G-12: the rim is closed. The three pillars come close to the platform, as in the data; people can step over its low edge, so nothing is cut off. Nothing raised.
- Arena (F-11) back to Ru'Aun Gardens (L-3): the dashed way past the door, the arrow and the name say where it leads. In 3D there is a double stone door at that end.

## Handoffs judged

- corridor-double-lines (surveyor) against corridor-wall-line (cartographer): the cartographer is right. The floor data reaches the outer line, and the low moulding before it rises only about 0.4 to 0.5 yalm.
- corridor-piers: kept on purpose, agreed (R-06 of the dungeon page, true width of a doorway).
- hollow-pillars, dais, dais-outline, stair-lines, exit-door, exit-label-far-from-anchor: agreed.

## Unsure

- There is no game map, so the landmarks and names could not be compared with one. The carved ring on the platform rests on the texture alone.
- The line under the title, "Map #6 - Southwest Entrance", comes from the zone's data. It could not be checked from this folder.
- If the zone's other arenas have the same shape, they need the same drawing (T-07). Only this map was seen.
""")
