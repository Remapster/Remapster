import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['under-ramp']['text']="By the remark corridor-under-stairs: the lower corridor (-13) turns east at its mouth (997, 1050) and runs on under the long stairs (8 to -2.5) into the round room at (1056, 1056). wall-122 and wall-123 on walls-hidden are its two sides, dashed, up to the edge of the round room at x 1037. They stand 4 px inside the walls of the stairs on purpose; in the data they lie right under those walls. The stairs' north wall is open from x 990 to 1003 on purpose, so that no line crosses the mouth: nobody walks from the corridor onto the stairs there, the stairs lie 21 yalms higher. The short dash at x 990 is the corridor's west end; people on the stairs walk over it. The south wall of the round room is a covered line under the stairs."
def sunk(i,corner,w,pair):
    d[i]['text']=("The four sunken floors of this round hall, 2 to 5 yalms under the walkways, are ponds: the brief lists them under Hollows with water, and by W-12 that goes before the 3D view, which shows bare ground. Their floor is left out. Decorator: please fill the four outlines with the pond class. This replaces what F004 settled (floor, no pits), as the water was not known then. "
    f"Two gaps in the kerb, at {w}, lead from the {corner} corner with the roots down into the water; each has a light shore line, as the water is shallow. {pair}, as the faint lines show. The corner itself is walked floor and stays dry. A root lies across the gaps, so it is not proven that players get past it. The low kerb across each pond has no line.")
sunk('sunken-north-west','broken','(917, 1034) and (906, 1045)','The water joins under two walkways')
sunk('sunken-south-east','broken','(1003, 1142) and (1014, 1131)','The water joins under two walkways')
for k in range(1,6):
    d[f'sump-{k}']['text']="The end of the channel, 2 yalms deeper than the rest, before a grating. The brief has water in it, so its floor is left out: decorator, please fill it as a pond."
h.append({"id":"small-water","for":["decorator","reviewer"],"text":"The brief's table Hollows with water also has about 40 patches of 3 to 7 square yalms in the two big halls. They are 2 to 4 px across, less than an outline would take, so they are left as plain floor.","applies_to":{"box":[790,1046,1322,1322]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Toraimarai Canal, 169/2, regeneration run, round r0

## This round
- Remark corridor-under-stairs (H-8): done. The lower corridor now turns east at its mouth and runs on under the long stairs to the edge of the round room, as two dashed lines 4 px inside the walls of the stairs. The stairs' north wall is open across the mouth, from x 990 to 1003; the rest of the stairs is as it was. The handoff under-ramp is rewritten.
- Hollows with water: the brief now lists them, and by W-12 (2026-12-31) each is a pond. The eight sunken floors of the two round halls and the five deep ends of the channels are cut out of the floor, for the decorator to fill. Until then they show bare paper. The four kerb gaps have a light shore line. This goes beyond the remark and changes what F004 settled.
- No open findings. Nothing else is changed.

## Left out or changed on purpose
- The dashed sides are not at their true place, which is right under the walls of the stairs: the remark asks for them a little inside.
- About 40 patches of water of 3 to 7 square yalms in the big halls, 2 to 4 px across: too small to outline.
- As before: pillars and nooks in the walls, low kerb walls, the 1.2 yalm step between the terraces of the big halls, and the narrow ledges along the deep tunnels.

## Unsure
- The mouth of the corridor now has no line at all, so it could be read as a way onto the stairs. If so, a short faint line there would set it right.
- Whether the sunken floors look like water in the game. The data says shallow water; the 3D view shows dark bare stone.
- Whether players get past the roots at the four kerb gaps.
- The west tunnels keep the plain tone (F009, for the data).
''')
