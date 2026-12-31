import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The three teleporter platforms now have the stencil the remark asks for, at the right places and size, and the old drawings are gone. Halls, corridors, doorways and stairs are clean and match the data and the game map. No new finding."
d['remarks']={"decorator:platform-stencil":"followed"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 75/4, regeneration ticket #814

No finding. Remark platform-stencil is followed: `teleporter-aht-urhgan` stands upright, 20 px square, at (832, 1184), (1216, 1184) and (1024, 1056), and the six old shapes are gone. All 16 cells are clean.

## Routes

The map has no exits; people come and go by teleporter.

- West teleporter to middle teleporter: F-9, G-9, G-10, H-10, H-9, G-9, G-8, G-7, F-7, G-7, H-7, H-8. Every doorway reads as open, and the three flights of stairs read as stairs. Nothing raised.
- East teleporter to middle teleporter: J-9, I-9, I-10, H-10, H-9, I-9, I-8, I-7, J-7, I-7, H-7, H-8. The mirror of the west, just as clear. Nothing raised.
- The three teleporter halls are the only ends. The platform in each shows why the way ends there. The niches in their walls are shut doors by the handoffs, and closed on the map.

## Checks

- Lint, reach, labels, leaders and decor-check are clean; `stops.geojson` is empty. Reach reports one island, which the handoff no-exits explains.
- Doors reports "no line" at _23t and _23u. Both are open: the gaps stand 3 px beside the door points, because of F002. A crop at zoom 8 shows nothing across them; a faint line in the cell picture is not on the map.
- Drops lists four spots, each 2.9 yalms long with a drawn line 3.4 yalms off, at the stair corridors. I took them for the edges beside the stairs and did not look at them in 3D.

## Unsure of

- **The other maps.** This folder holds only 75/4, so I could not compare the platforms with those of the zone's other maps.
- **Size.** The stencil is 20 px here, by the remark, though L-06 says a stencil stands in its own size, 24 px. The remark goes first.
- **Pillars.** Eight free-standing pillars of about 9 to 11 square yalms are left out, close to the limit of 9 in W-08. The game map does not draw them.
- **Tone.** Halls about 4 yalms apart have the same tone; only the stairs show the climb. H-01 allows that on a map with little height.
""")
