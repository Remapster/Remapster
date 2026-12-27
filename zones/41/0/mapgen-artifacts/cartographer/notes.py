import json
p='out/handoff.json'; h={e['id']:e for e in json.load(open(p))}
def s(i,t,b=None):
    h[i]['text']=t
    if b: h[i]['applies_to']={'box':b}
s('closed-tower-gate',"The gate to Delkfutt's Tower is closed by roots (zil_in_hani_m), so the great wall runs on across it on purpose. By E-11 the way behind it is left out, floor and walls. Decorator: no stairs, exit label or arrow there. The tower itself is a landmark of the game map and stays. The roots are not drawn.",[756,755,816,781])
s('closed-north-west-cave',"Six rocks (qf_rock1, qf_rock2) close the cave at (573, 688): the wall there is on purpose, and by E-11 the way west of it, to x 460, is left out. Decorator: no name, exit label or arrow there.",[458,646,580,696])
s('closed-south-east-cave',"Five rocks (qf_rock1, qf_rock2) close the cave at (1136, 1379): the wall there is on purpose, and by E-11 the way south of it, to y 1427, is left out. The game map still shows that way. Decorator: no name, exit label or arrow there.",[1126,1373,1146,1430])
s('field-is-the-map',"The map has no exit left on purpose: all three are closed. The snow field with its caves is the floor players are on, at full strength.")
s('main-floor-20',"The main floor of the height tone is set to 20 yalms by hand: the snow field. The floor with the most area lies at 19.85. The low south-east cave has nearly the plain colour as well.")
h['plateau-ledges']={"id":"plateau-ledges","for":["decorator","reviewer"],"text":"The paler lines ledge-1 to ledge-6 are plateau edges that nobody reaches in the original either. They are not behind a closing, so E-11 does not take them out."}
json.dump(list(h.values()),open(p,'w'),indent=1)
open('out/report.md','w').write("""# Dynamis - Qufim, 41/0: cartographer, round r0

This run is for a regeneration ticket (#350): what lies behind a closing is left out (E-11). There were no remarks and no findings.

| place | what blocks it | what changed |
|---|---|---|
| F-6, gate to Delkfutt's Tower | roots `zil_in_hani_m` | floor and paler walls behind the gate taken out; the great wall runs across |
| D-5 and E-5, north-west cave | six rocks, `qf_rock1` and `qf_rock2` | floor and paler walls west of (573, 688) taken out; the wall there closes the cave |
| I-11, south-east cave | five rocks, `qf_rock1` and `qf_rock2` | floor and paler walls south of (1136, 1379) taken out; the wall there closes the cave |

The closings agree with where the reached floor of `walkable.geojson` ends, to about 2 px in the caves. At the gate that floor ends 2 to 6 px before the great wall, which stays straight.

**Left as it was.** Everything else, with the height tone's main floor at 20 yalms. The paler plateau ledges stay: nobody reaches them in the original either, so they are not behind a closing.

**Checks.** `svgq finish`: lint, reach and doors are OK. Its drops check is not: it lists 87 drops beside walked floor with no line that it does not find in the original. They were not looked at one by one, as the ticket asks to leave the rest.

**For the decorator.** Stairs and names behind the closings, and the label "Sea of Shumeyo".

**Unsure**

- The game map still shows the south-east cave going on to about y 1425. The drawing stops at the rocks, by E-11.
- The rocks and roots are drawn as a plain wall line; nothing says what they are.
""")
