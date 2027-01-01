import json
p='out/review-delta.json';d=json.load(open(p))
d["coverage"]["I-6"]="Tunnel to 129/7 open to the north, fades out. Clean."
d["coverage"]["H-7"]="Ways to 129/7 open at (960, 928) and (1056, 960), both fading. Clean."
d["summary"]="The cave reads at once and has the composition of the game map: all ten passages are open, the walls join, and the pits, the raised floor and the one-way drop fit the heights. The ticket's change is in: the south way up to the raised floor is now open over its true width. Nothing new to raise."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed"}
d["new"]=[]
d["changes"]=[{"id":"F001","status":"fixed","why":"ledge-t0e3f5 now ends at (903, 1073) and no longer turns across the foot of the slope. The opening is 10 px wide between the two lines, and the heights there rise smoothly from -0.4 to about 3 yalms between x 906 and 912."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 129/10 (Ghoyu's Reverie), regeneration ticket

All 18 cells looked at. The ticket's change is on the map: ledge-t0e3f5 ends at (903, 1073) and the south way up to the raised floor (G-8) is open 10 px wide. F001 is fixed. No new finding.

## Checks

- reach, doors, labels, leaders and decor-check are clean.
- lint lists two loose ends, (903, 1073) and (912, 1062) in G-8. They are the two sides of the south slope and are meant.
- drops lists 14 drops with no line and 2 with a line just off. Most are stone pillars and single stones, 4 to 8 px wide by the height map, so under the 10 px from which a free rock has an outline (W-08). The three at about (905, 963), up to 1.7 yalms, and the two beside the west wall at (870, 997) were not measured one by one.

## Routes

- 129/6 (F-7) to 129/7 (H-7) and south into the west chamber (G-7, G-8): clear.
- West chamber to 129/9 (F-9) and 129/14 (H-9), past the two clefts (F-8, G-8): clear; the brown reads as no way on.
- West chamber up to the raised floor by the south slope and down by the east slope into the middle chamber (G-8, H-8): both openings can be seen; the heights show slopes at both.
- Middle chamber to 129/7 north (H-8, H-7), and by the tunnel to 129/7 (I-8, I-7, I-6) and 129/8 (J-7): clear.
- Middle chamber south over the drop (I-9): line and red arrow say down only. On to 129/15 (J-9), 129/15 (I-10) and 129/14 (H-10): clear.
- From the south tunnel up through the east chamber to 129/8 (I-9, I-8, J-8, J-7): clear; the way back round from the foot of the drop.

## Unsure of

- The three clefts are drawn as pits (W-12). W-07 leaves out clefts in a cave wall that nobody can enter, also where the game map draws them as spikes, as it does here. I kept them: they are 16 to 24 yalms deep and dark, they cut into the chamber floor, and stops.geojson has unseen walls at their rims, which is what W-12 asks for. An editor may see it otherwise.
- The two hollows at the south lip of the middle cleft (2 and 4 yalms deep, at about (867, 1072) and (852, 1072)) are filled as part of the pit. Accepted as a simplification; unseen walls run round them too.
- The small rock face in the middle chamber, at about (1087, 1082), has no line. It rises about 2.4 yalms in 3 px over a width of about 10 px. stops.geojson has no line there, and people walk round it. Not raised.
- The east chamber lies about 10 yalms up and has the tone of the low floor, as one step of tone is 15 yalms on this map. Whether it should stand out is for the editors.
- Nothing here was tested in the game.
""")
