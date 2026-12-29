import json
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
D,R="decorator","reviewer"
json.dump([
e("wall-lines-moved",[R],"The traced lines of the chambers and corridors lie 3 to 4 px inside the floor, along brackets and the low trim at the wall's foot. In 3D the walls stand at the floor's edge, so the lines were moved out to it.",[798,898,1316,1163]),
e("narrow-mouths",[D,R],"The short ticks at every chamber and hall mouth are the door frames: the opening is about 7.5 yalms, the corridor 11. The game map draws the mouths as wide as the corridor (dungeon R-06).",[798,898,1316,1163]),
e("hall-wedges-drawn",[D,R],"The two wedges in the hall's west and east walls are real walls, about 7 yalms deep. The game map leaves them out; both are drawn, alike.",[1062,1010,1234,1038]),
e("hall-slants",[R],"The four slanted walls where the hall narrows are one straight line each; in the data each has a small jog, under 1.5 yalms. The floor pockets behind them are left out.",[1100,970,1196,1078]),
e("hall-corners-square",[R],"The four doorstep ends outside the hall are left out and the wall is closed there. The low plinths set across the hall's corners and at its walls, and the four small posts, have no line.",[1062,938,1234,1112]),
e("no-stairs",[D],"The corridors change height by smooth ramps, not stairs. The area names in the drawing are working names: the game map names no area. The dark lumps at (952, 1052) are fallen rocks.",[798,898,1316,1163]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Outer Ra'Kaznar [U1], map 275/11, round r0

First drawing. There were no remarks and no findings.

- Drawn: four chambers, the corridors between them, the great hall, and the corridors to maps 275/10 (south) and 275/12 (east). All of it is one level, with laid floor and built walls.
- Moved on purpose: the traced lines of chambers and corridors lay 3 to 4 px inside the floor. They now run along the floor's edge, where the walls stand in 3D and where the game map has them, within a few px.
- Chamber and hall mouths, and both passages, have the width of their door frames, narrower than on the game map.
- The hall's two side wedges are drawn, although the game map leaves them out. The slanted walls in its middle are one line each.
- Left out: the four doorstep ends outside the hall, the floor pockets behind the slanted walls, brackets, lamps, plinths, small posts and fallen rocks.
- Checks: lint, reach and doors are clean. The drops report still lists eight short drops at the plinths and small posts in the hall, and four at the slanted walls, which are drawn about 2 yalms off.

Unsure of:

- The wedges: right by the data, but a difference from the game map.
- The door frame ticks: only 3 px long, so they may look fussy at normal size.
- The ways past the two passages are 32 px long and as wide as the door. The game map draws nothing there.
''')
