import json
f='out/handoff.json';h=json.load(open(f))
for e in h:
    if e['id']=='chamber-pillars':
        e['id']='chamber-wall'
        e['text']="The chamber's wall is one plain circle on purpose, radius 27 px, as the remark chamber-round asks and as the game map draws it. The niches and ribs that the height map, the texture map and the walkable floor show along it are left out: the niches lie above a sill about 4 yalms over the floor, with no way up. The wall is open only to the west, y 1307 to 1317. The game map's circle is about 3 px larger all round."
json.dump(h,open(f,'w'),indent=2);open(f,'a').write('\n')
open('out/report.md','w').write('''# Map 198/14, cartographer, round r0

## Remarks
- chamber-round: done. The wall of the round chamber (L-10) is one plain round built wall, radius 27 px round (1568,1312), without notches. It is open only to the west, at x 1541 between y 1307 and 1317, and the floor ends at the new line. The way in, the door and the plain floor at the machine are as they were.

No findings. Nothing else in the drawing was changed.

## Left out or moved on purpose
- The ribs, the sill and the niches of the chamber's wall, as the remark asks. No upper level.
- The machine: the drawing has plain floor there.
- Door _5ia: it stands at the machine, in no wall. The doors check still reports it, and that is no mistake.
- The niches along the hall's walls: each wall is one straight line.
- The cave wall beyond the west mouth, which belongs to 198/16.

## Unsure
- The game map's circle is about 3 px larger all round than the radius the remark gives. I kept the remark's 27 px, which fits the wall at the floor.
- The hall's walls could lie up to about 2 px further in or out, as their foot is a slope.
- The shape of the way west of x 1472 comes from a 3D view and the game map, not from this map's data.
''')
