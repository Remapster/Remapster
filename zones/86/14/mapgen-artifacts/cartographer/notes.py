import json
b=lambda *x:{"box":list(x)}
H=[
("wing-ledges",["decorator","reviewer"],"ledge-1 and ledge-2 are high drops: both wings (about 0 yalm) end over the main hall (about -10). The game map draws both lines. The drop looks one-way, from the wing down to the hall; I have not proved that people can jump there, so weigh the red arrow (E-09).",b(970,972,1080,1012)),
("wing-lip",["reviewer"],"The lip of the west wing (piece P7) overhangs the hall by a few px. It is drawn as the ledge only, with no floor-L1 piece and no hidden wall: the hall floor under it is a narrow strip.",b(968,984,988,1012)),
("pools-in-the-way",["decorator","reviewer"],"The floor runs on through four shallow pools, at (996, 876), (1044, 852), (944, 1048) and (1108, 1068), as on the game map. The heights measured across each have no step over 1 yalm. That people can wade through is not proved. Water put under this floor would not show.",None),
("pond-chambers",["decorator","reviewer"],"Two pond chambers nobody walks in, west and north. The game map has only a green patch and lets the walls end; I drew the true rock wall round them at half opacity (wall-1, wall-2, F-03). They need the pond fill up to the floor edge to make sense. The rock pillars in them are not drawn.",b(896,1088,1088,1216)),
("pond-south",["decorator","reviewer"],"Small pond against the wall: the floor is cut out along its shore and needs the pond fill, up to wall-3.",b(1032,1224,1058,1251)),
("wall-holes",["reviewer"],"The short dark horns in the rock are left out on purpose and the wall is closed across them: they are no ways, and the game map has none.",None),
("low-rock-steps",["reviewer"],"Rock steps of about 1 to 2 yalm along the foot of the walls and on the ramps have no line: short, broken pieces that the game map leaves out. The drops report still lists them. The bars it lists at the doors and passages are the cut-off door frames.",None),
]
o=[]
for i,f,t,a in H:
    e={"id":i,"for":f,"text":t}
    if a:e["applies_to"]=a
    o.append(e)
json.dump(o,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Everbloom Hollow, map 86/14, round r0

There were no remarks and no findings.

## Drawn
- One cave with natural walls and natural floor, from the traced lines, with strays cut and gaps closed.
- The ledges at both ends of the main hall (wing-ledge-west, wing-ledge-east).
- The four passages, open, each with a short way past it. The two doors inside the cave are open at the tunnel's full width.
- The rock round the west and north ponds at half opacity, and round the south pond as a wall.

## Left out or changed on purpose
- The small holes in the rock (wall-holes): the wall is closed across them.
- The traced lines across the four shallow pools (pools-in-the-way): the floor runs through.
- Rock steps of about 1 to 2 yalm along the walls and on the ramps. `finish` still lists these drops.
- A piece of upper floor for the overhanging lip of the west wing (P7): only its ledge is drawn.

## Unsure
- Whether people can wade through the four pools. The heights have no step over 1 yalm there.
- Whether people can jump down from the wings into the hall.
- Whether the editors want the pond chambers outlined: the game map does not outline them.
- The ways past the passages follow the zone seen from above, over the rock roof, so their sides are approximate.
""")
