import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-9":"unchanged, walls whole","J-8":"unchanged, way to the next map open and fading out"})
d['summary']="The bowl of the G-7 chamber now has its rim line and an arrow into it, four big rocks are outlined and the H-7 chamber has its egg racks. All three open findings are fixed and nothing new was found. The rest of the map is as it was: every way open, exit and passage clear."
d['changes']=[
 {"id":"F001","status":"fixed","why":"ledge-tcf4b7 crosses the neck and runs round the bowl to the chamber wall at both ends. Height profiles across it in the south, west, north-west and east show the drop from about -1 to -5 starting at the line or within about a yalm of it, so it stands at the top of the slope. No gap is left, and that is right: no side is an easy way out."},
 {"id":"F002","status":"fixed","why":"wall-taf7c8, wall-t04657, wall-t81b96 and wall-t16bde are closed outlines that fit the rocks in the texture, with no floor in them and no hole fill. Leaving out the round boulder in the G-9 chamber is fine: it is only about 2 yalms high."},
 {"id":"F003","status":"fixed","why":"The four racks lie where the texture has them, two upright and two level, four eggs each, clear of the rock and the walls. The likeness to map 1 cannot be checked from this folder."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of loop 2, map 208/8 (Quicksand Caves)

F001, F002 and F003 are fixed. No new findings. The 18 cells asked for were looked at. Lint and doors report nothing; reach lists only the bowl in G-7, which is cut off on purpose.

My first review missed the rim of the bowl in G-7 (F001, medium). I judged the chamber by its walls and the trap floor and did not measure the slope. The drops tool does not list it either, so a slope like this needs a height profile.

## Unsure of

- **Likeness to the other maps (Z-01)**: this folder holds map 8 only. For the zone review: do the egg racks match egg-rack-1 on map 1 in circle size and line, and has map 6 a red arrow at the same kind of rim?
- **Red arrow in G-7**: right for the rim by E-09, but it is long for this chamber. Its head lies over the trap floor and it crosses the dashed line of the cave way, so it may be read as a sign for the trap floor, which gets none (R-07). It is the stencil's own size, so I left it.
- **Trap floor in G-7**: plain floor by R-07, though W-11 fills open holes with floor below. The editors may want to say which counts for a lid that drops people.
- **Drops with no line**: 31 are listed beside walked floor. I measured the bowl and several rocks, not each of the 31; the cartographer's handoff says they are rocks, the shaft and the tunnel past the exit.
""")
