import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave reads at once and its walls keep to the floor's edge and to the game map's composition. All four passages are open, both ramps to the raised middle are free, and the chasm and the small pit are drawn as pits. No fault found."
d['coverage'].update({
"H-7":"chamber, north-east branch and tunnel match the texture; pit wall-2 is a real shaft about 4 yalms deep in the 3D view, with walkable floor on its south side",
"H-8":"chasm is sheer in 3D and its rim fits the game map; north ramp open, a slope between two flanks, so the loose ends of ledge-2 and ledge-tea9f8 that lint lists are where the drop runs out; both sunken ledges are true drops, closed as meant",
"H-9":"west ramp open between ledge-t675a9 and ledge-1, a slope without steps in 3D; the arrow runs from the raised middle to the lower floor; the undrawn drops listed here are standing rocks and wall feet"})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 129/5, Ghoyu's Reverie

No findings. All 9 cells were looked at beside the heights, the texture and the game map; the ramps, the pit and the chasm also in 3D.

The checks: reach, doors, labels and leaders are fine. lint lists two loose ends, both at the north ramp, where the drop runs out. Of the drops with no line, I measured or looked at the tallest ones in the hall and the tunnels: door frames, standing rocks and wall feet. I did not follow up each of the shorter ones.

## Unsure

- **The chasm's full shape** (1044 to 1110, 1034 to 1096). The game map draws only the rim by the hall and lets its lines run out. The map shows the whole shaft, as the data has it. I took that as right (M-01, M-03); an editor may prefer the shorter form.
- **Pit or hole.** The walkable data counts parts of the chasm's bottom, 24 yalms down, and the bottom of the small pit at (1036, 868) as floor. I found no way on from either in the heights and the 3D views, so the pit fill (W-12) looks right. I did not check in the game whether a player can drop in.
- **The two sunken ledges** at the chasm's west rim, about (1040, 1052) and (1042, 1068), are only about 10 px wide. They are true drops of 2 and 4 yalms, so they have their lines (W-05), but at full view they look like small loops.
- **The raised middle** has the same tone as the hall, as 4 yalms are less than one step of tone (15 yalms on this map). Its ledges, the shadow at their foot and the arrow show the height.
""")
