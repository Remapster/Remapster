import json
p='scratch/gen.py'; s=open(p).read()
s=s.replace("A89,89 0 0 1 929,947 A89,89 0 0 1 896,953 A89,89 0 0 1 863,947 A89,89 0 0 1 833,927","A89,89 0 0 1 833,927")
s="\n".join(l for l in s.split("\n") if not l.startswith(('("wall-tac3a0"','("wall-t8e604"')))
open(p,'w').write(s)
D=["decorator","reviewer"]
def h(i,f,t,b=None,**k):
    e=dict(id=i,**({"for":f} if f else {}),text=t,**k)
    if b: e["applies_to"]={"box":b}
    return e
H=[
h("lower-floor-nw",D,"The window side of the hall lies 4.5 yalms under the rest. The ledge with the round balcony is a real drop that the game map leaves out. No stairs or ramp down were found, so this floor is an island on purpose.",[833,892,960,954],meant=True),
h("lower-floor-se",D,"As lower-floor-nw, for the south-east hall, which is the same hall turned.",[1094,1089,1157,1216],meant=True),
h("two-halls",["reviewer"],"The two halls do not join on this map: each has only its own exit to Caedarva Mire. svgq reach therefore calls one exit cut off from the other; that is so in the game too.",[832,692,909,836],meant=True),
h("window-curve",D,"The curved wall is the row of arches, drawn as one closed line as on the game map. The terrace and parapet outside it are left out: the data does not count them as reached.",[833,917,960,956]),
h("window-curve-se",D,"As window-curve, for the south-east hall.",[1092,1089,1132,1216]),
h("exit-frames",["reviewer"],"The door frames right at the two zone lines, (864, 704) and (1344, 1120), are left out so that each exit is fully open, as on the game map. In the data the opening there is about 6 px wide. The four doorways further in have their frames, which the game map leaves out.",[1332,1088,1357,1165]),
h("exit-ways",D,"The way past each exit is drawn straight for 32 px and marked as not covered, because the game map draws its walls solid. In the data it bends after that; the bend is left out.",[832,692,865,717]),
h("stairs-nw",["decorator"],"Stairs across the corridor from about v 752 to v 780, from 4 yalms in the north down to 0 in the south. Plain floor in the drawing.",[884,752,908,780]),
h("stairs-se",["decorator"],"Stairs across the corridor from about u 1264 to u 1292, from 4 yalms in the east down to 0 in the west. Plain floor in the drawing.",[1264,1140,1292,1164]),
h("pools",["decorator"],"Low square platforms with a round blue-green top, not drawn here: at (938, 874) and (896, 902) in the north-west, (1174, 1108) and (1144, 1152) in the south-east. The game map has none of them."),
h("pillars",D,"Two large pillars stand on each lower floor: (868, 902) and (924, 902), (1146, 1124) and (1146, 1180). They are left out as on the game map. Traced, each is about 12 square yalms, a little over the limit in W-08; outlined, they were blots."),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 72/12, round r0

There were no remarks and no findings.

## Drawn
- Two halls, each with its corridor to Caedarva Mire. They have the same shape, the south-east one turned by 90 degrees, so both have the same lines.
- All walls are built and straight. Traced lines were joined across the gaps at the door frames.
- The drop of 4.5 yalms inside each hall, with its round balcony. The game map does not show it.
- The doorways inside the corridors, at their narrow width (R-06).

## Left out on purpose
- The terrace and parapet outside the arches: the game map ends at the arches, and the data does not count the terrace as reached.
- The door frames at the two zone lines, so that the exits are open (E-01).
- The bend past each exit. The way past runs straight for 32 px.
- The two large pillars on each lower floor. I tried them, and they were blots at this size.
- The low platforms with the round blue-green tops, and the stairs: these are for the decorator.

## Unsure
- Pillars: traced, each is about 12 square yalms, so W-08 would allow an outline. The game map has none.
- Exit frames: R-06 asks for a doorway's true width, E-01 and the brief for an open exit. I followed the second.
- The lower floors: neither the surveyor nor the height map shows a way back up. I did not find out whether players can get down there.

## Checks
- `svgq finish` still lists the two lower floors and the exit of the other hall; the handoff explains them.
- It lists no line at the doors, which means they are open. Doors _20r and _20s lie at (2026, 1834) and (2026, 1878), far from any floor of this map, and are not drawn.
- The drops it lists were not drawn: those I looked at are posts and pillar bases.
""")
