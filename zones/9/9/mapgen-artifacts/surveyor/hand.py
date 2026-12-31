import json
p='out/handoff.json'; d={x['id']:x for x in json.load(open(p))}
for k in('southwest-wing-missing','open-arch-west','hall-step'): d.pop(k)
A={"box":[209,209,303,303]}; R="surveyor:only-the-floor-players-reach"
d['half-columns']['text']="The small round bites along the corridor walls are half columns set in the wall. The wall lines run straight past them, as the game map does. At the six portals of the loops the cut goes through a half column, so the traced lines bend in by about 3 px at their ends: draw them straight to the portal."
d['upper-pieces-no-floor']['text']="Narrow ledges of the wall mouldings (4 to 6 yalms) and tops of the door columns (14) are marked notfloor in the trim: draw no bars, walkways or ledges for them. The cover lists some as reached by the data; they are strips high on the walls."
d['removed-shapes']['text']=f"By {R} the trim takes away shapes the game map draws: the round hall, the south corridor and south room, and the outer bends of the three loops. Nobody gets there. The double room and the corridor to Beaucedine Glacier, which the game map also draws, never were in this map's data and are left off with them. Else the trim removes only ceilings and walls more than 3 yalms over the floor."
d['one-flat-laid-floor']['text']="All floor that stays is one level, about 0 yalms, and laid stone between built walls. In the height picture there is no hole, pit, drop, stairway or water. The low step near the walls of the rooms is about 0.3 yalm and has no line and no tone of its own (H-04). The data keeps no room apart: the square and long rooms are halls, floor with walls (R-02)."
d['ends-at-portals']={"id":"ends-at-portals","for":["cartographer","reviewer"],"applies_to":A,"text":"The pictures end at the nine portals, in px: y 928 (x 979 to 1005); x 1136 (y 851 to 877 and y 915 to 941); y 912 (x 851 to 877 and x 915 to 941); x 928 (y 1043 to 1069); x 1120 (y 979 to 1005); y 1136 (x 1107 to 1133 and x 1171 to 1197). Each lies on a zone line of the brief. The empty paper behind them is no gap in the data: the floor there was taken off. The mouths are open, with no wall across. Some traced walls stop about 6 px short, because the wall behind was cut away with the floor: both walls at y 928, the north one at x 928, the south one at x 1120. Draw them on to the portal. The portals themselves are not in the 3D shapes."}
json.dump(list(d.values()),open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Pso'Xja 9/9: trim

## Trim

One trim, `halls`. It now shows only the floor players reach: the north, east and west rooms with their corridors up to the nine portals. It is one floor at about 0 yalms; no floor lies over another.

- `cut` 3 yalms over the floor: takes off the ceilings.
- `notfloor`, 3.7 to 20 yalms: wall mouldings and column tops, thin strips high on the walls.
- New: eight boxes behind the portals, each with a `scenery` (out of the floor count) and a `cut` (off the pictures). They hold the round hall, its three corridors behind the portals, the south corridor and room, and the bends of the three loops.

`scenery` alone left the hall and the bends standing in the pictures, so each box needs both.

Cover: passed, 100% of the target. The target went from 4012 to 2195 square map units. The wall preview has 33 lines, with the default settings, and none across a portal.

## Remarks and findings

- surveyor:only-the-floor-players-reach: done, with the eight boxes as the remark gives them. The picture shows no part of the three groups of rooms lost.
- Findings: none.

## The regeneration ticket

The floor behind the portals is gone from the trim. The fading corridors and the coloured waves are for the later roles. In `handoff.json` the entries about the round hall, the open arch and the south-west wing are gone, as that floor is no longer drawn; `ends-at-portals` is new.

## Unsure

- That nobody gets behind the portals rests on the remark and its test in the game. The data here does not show it: its simulated walker passes the portals and counts the floor behind as reached. What agrees is that each of the nine portals lies on a zone line.
- The cuts shorten four wall lines by about 6 px at three portals. I kept them, since the pictures are then free of floor nobody reaches; the handoff says to draw the walls on.
- The remark's own box covers only the south-west quarter of the place. I followed the places in its text.
""")
