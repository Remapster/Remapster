s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
# walls meet on straight stretches, not at corners
r("p('wall-td65d9',W,ring)","p('wall-td65d9',W,'M792,1037 L'+ring[1:]+' L792,1011')")
r('"M780,1011 L968,1011"','"M792,1011 L956,1011"'); r('"M780,1037 L968,1037"','"M792,1037 L956,1037"')
r("p('wall-lift-hall-n',W,n)","p('wall-lift-hall-n',W,'M956,1011 L'+n[1:]+' L1092,1011')")
r("W,'M'+s[1:])","W,'M1092,1037 '+s+' L956,1037')")
r('"M1080,1011 L1139,1011 L1139,928"','"M1092,1011 L1139,1011 L1139,940"')
r('"M1080,1037 L1139,1037 L1139,1139"','"M1092,1037 L1139,1037 L1139,1127"')
r('"M1165,928 L1165,1139"','"M1165,940 L1165,1127"')
r('"M1139,928 L1120,928 L1120,864 L1184,864 L1184,928 L1165,928"','"M1139,940 L1139,928 L1120,928 L1120,864 L1184,864 L1184,928 L1165,928 L1165,940"')
r('"M1055,1139 L1139,1139"','"M1055,1139 L1139,1139 L1139,1127"')
r('L1165,1152 L1165,1139"','L1165,1152 L1165,1127"')
# piers without a beak
for a in (" L764,1052"," L720,1052"," L720,996"," L764,996"): r(a,"")
open('scratch/build.py','w').write(s)
import json
H=[
("shrine-half",["editor","decorator","reviewer"],[732,1004,761,1044],"The domed shrine (4 yalm high). The data has only its east half; to the west is a half-round opening, 10 px in radius, with nothing under it. The outline follows exactly that, so it is lopsided on purpose: the floor west of the opening is walkable in the data. Inside the dome are the treads of a spiral stair, about 2 yalm under its rim. No hole or pit mark is set. Editor: what does one see there in the game - does a second half close it, does it open, and does a stair lead down? If it is a whole dome, the outline becomes round."),
("rubble-line",["decorator","reviewer","editor"],[1012,1137,1056,1167],"Fallen blocks fill the south corridor from side to side, so a natural wall line closes it at their east front (E-01). The blocks lie from there west to about x 1012, on plain floor: rocks there would explain the line. That nobody gets over them comes from the simulated walker, not from a test in the game."),
("beyond-rubble",["decorator","reviewer","editor"],[958,1137,1056,1167],"Floor behind the rubble that nobody reaches: pale walls on purpose (F-03). Its west end is a black opening in the game with no geometry, exit or passage behind it, so a pale wall closes it (E-01). No label, no arrow, no fade. Editor: say so if a way is known there."),
("lift-door",["editor","decorator","reviewer"],[1007,1007,1041,1041],"Door _i9h stands on the west edge of the lift, in the open hall, with no wall beside it: 8 yalm wide, 5 tall. By its place it is the gate of the lift, there while the lift is away; this is a guess, no picture shows it. The way is left open. A marker may be wanted."),
("lift",["decorator"],[1007,1007,1041,1041],"The lift is level with the hall floor: no shaft and no ledge. It needs its Elevator label. Four columns of about 1.5 yalm stand at its diagonals and carry a stone ring overhead; too small for walls, left out. The two rings in the hall floor are steps under half a yalm, no line."),
("platform",["decorator","reviewer"],[1136,874,1168,918],"Solid stone platform, 2.5 yalm high, with a line round it and stairs on its south side, x 1146 to 1158, y 903 to 918. The two short lines beside the stairs end free on purpose, where the drop falls under half a yalm. Nothing lies under it, so no dashed walls. The exit to Beaucedine Glacier is on top of it, with no opening in any wall: people are carried from there."),
("south-stairs",["decorator"],[1090,1094,1166,1166],"Two flights of stairs, drawn as plain floor: one down the east corridor, about y 1094 to 1139, one going on west down the south corridor, about x 1139 to 1094."),
("small-things-left-out",["decorator","reviewer"],[700,864,1186,1167],"Left out on purpose: the half-round pilasters along the corridors and in the north room (1 yalm deep), the frame of door _i95 at x 960 (0.6 yalm on each side), and the four small posts round the shrine at about (729,1001), (755,1001), (729,1047), (755,1047). The five larger piers of the round room are drawn."),
]
L=[]
for i,f,b,t in H:
    e={"id":i,"for":f,"text":t,"applies_to":{"box":b}}
    if i=="beyond-rubble": e["meant"]=True
    L.append(e)
json.dump(L,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 9/104 (Pso'Xja), round r0

First drawing. There were no remarks and no findings. This map has no game map, so shapes and positions come from the data.

**Drawn:** the round room with its shrine, the west corridor, the lift hall, the east corridor, the north room with its platform, and the south corridor. All is laid stone, so walls are built and straight; only the rubble has a natural line. No place is a room of its own.

**Changed from the traced lines**
- Added the side walls along the two flights of stairs, which the trace leaves out.
- The shrine follows the dome's east side and the opening west of it, in place of the traced hexagon.
- The platform's line runs on round its front and along the stairs.
- Pilasters 1 yalm deep, the lift's columns, small posts and the frame of door _i95 are left out.

**Unsure**
- The shrine: half of it is missing in the data, and what one sees in the opening is not known (handoff shrine-half).
- The rubble is closed on the word of the simulated walker (rubble-line, beyond-rubble).
- Door _i9h at the lift is taken for a gate that opens and shuts (lift-door).
- The exit to Beaucedine Glacier is placed by hand on the platform. No way out is modelled there.
""")
