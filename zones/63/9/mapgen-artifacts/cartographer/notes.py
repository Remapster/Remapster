import json
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
R=["reviewer"];D=["decorator","reviewer"]
json.dump([
e("chasm-pits",D,"Known difference from the game map, which draws the chasm as one open floor. The data has lava there, about 27 yalm under the ledges, and nobody walks on it. It is drawn as six pits (W-12) between the ledges, the four bridges and the ramp. The lines round them are the pits' own outlines, also where they run along the rock.",[1040,576,1090,1472]),
e("ledges-widened",R,"The ledges of the chasm are about 6 px wide in the data. Their edge on the lava side is moved up to 2 px outward, so that floor shows between the two lines. They narrow to a point where they end in the rock; those ends are dead ends in the data too.",[1040,676,1090,1364]),
e("bridges-one-level",R,"Ledges, bridges and ramp are on floor-L0 with the tunnels, although the brief lists them as level 1: they join without a step and no walked floor lies under them, so there is nothing for walls-hidden.",[1024,640,1088,1364]),
e("shelves-left-out",R,"Left out: the shelf at 26 yalm in the east cliff (P37) and the narrow shelves at about 32 yalm. No way leads to them and the game map does not show them.",[1040,636,1090,1412]),
e("narrow-doorways",R,"The ten doors _jrb to _jrk stand in narrows of the rock. The walkable floor there is about 6 px wide, less than the 16 px door box. The walls are drawn about 8 to 11 px apart, so svgq doors reports a wall through each; the way is open at all of them (R-06 of the dungeon page).",[727,664,1256,1384]),
e("small-pools",D,"Each of the five small chambers has a lava pool in its middle that people can walk over. It is plain floor here, as on the game map; the drops of about 2.5 yalm that measure.py reports there are the pools' rims.",[640,704,1272,1268]),
e("southeast-pools",D,"The two pools in the south-east chamber are pits: lava about 3 yalm under the floor. The narrow way between them is the only way across. The dark arms north and south of them are roofs of lava tunnels and are left out.",[1294,1378,1330,1438]),
e("blind-ends",R,"These two tunnels end at solid rock, so they are closed on purpose. This is the one near (992, 1072); the other is near (1228, 1124).",[970,1040,1012,1082]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Lebros Cavern, map 63/9, round r0

There was no feedback and there were no findings.

## Drawn
- All tunnels and chambers as natural ground with natural walls, from the traced lines, with small nooks left out.
- The chasm: two ledges, four bridges and the ramp as floor, and the lava between them as six pits.
- The two pools of the south-east chamber as pits.
- The six passages to maps 63/4, 63/5 and 63/8, open, with a short way past each.

## Moved or left out on purpose
- The ledges are up to 2 px wider on the lava side than in the data, so that their floor can be seen.
- False traced lines at the lava squares, the rims of the five small pools, the arms of the south-east chamber, and shelves nobody reaches.
- Bridges and ledges are on floor-L0: nothing walked lies under them.

## Checks
- `svgq lint` and `svgq reach`: nothing found.
- `svgq doors`: ten doors reported. They stand in narrows of the rock, narrower than the door box, and are open.
- `measure drops`: 30 without a line beside walked floor, the tallest 3.3 yalm. By their positions they are rims of the small pools, edges of the data at passages, and short uneven spots along the tunnel walls. I did not look at each in 3D.

## Unsure
- The chasm as pits: the game map shows it as open floor, so it looks quite different.
- The way past the passages is a straight piece of 36 px. The next maps may bend sooner.
- compose dashes the sides of two passages (1216, 864 and 896, 1248) and not of the other four. I left its judgement.
''')
