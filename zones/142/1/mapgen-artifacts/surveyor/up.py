import json
p='out/handoff.json'; d=json.load(open(p)); m={e['id']:e for e in d}
m['pool-west']['text']="Water, not a pit: a shallow pool with stalagmites standing in it, its flat dark bed about 1 yalm below the floor round it, and nobody walks there. brief.md and `extract water` both show it as water (about 520 square yalms). The game map has a faint darker patch there and no shore line. The short traced line inside its south part is no wall."
m['pool-east']['text']="A second, smaller pool of the same kind (about 220 square yalms), with stalagmites: also water in brief.md and in `extract water`, and no pit. The geomagnetic fount marker stands in it. The game map shows plain ground, and the last drawing followed that. The traced line on its north-east edge is a piece of its bank, not a wall."
m['rock-pillars']['text']+=" Two larger rock masses also stand free in the floor, and the game map draws both: one beside the west pool, near (196.5, 285), and the long one near (241, 280). The preview gives both a line. None of these white shapes is a hole or pit in the ground."
m['low-rise']['for']=["cartographer","reviewer"]
m['low-rise']['text']="The single traced line in the middle of the large cave runs along a long low rock, with floor people walk on all round it and none on it. The game map draws nothing there. The line is open; F002 settled that the rock has a closed ledge."
m['exit-tunnels']['text']+=" The style guide (E-02) draws the way past an exit as far as the game map draws it, so the last piece of floor in the data need not be drawn."
json.dump(d,open(p,'w'),indent=2); open(p,'a').write("\n")
open('out/report.md','w').write("""# Yughott Grotto, map 142/1: surveyor's report, r0

This run brings the map to the style guide of today. The trim needed no change, so the ground under the later roles stays as it was. The handoff has corrections.

## Trims

One trim, `cave`. The map has one level of floor in one piece, and none of it lies over other floor.

- Cut everything more than 3 yalms over the floor: the rock roof.
- Cut at 1.5 yalms over the small side tunnel at (205 to 210, 291 to 294), whose roof is under 3 yalms high in parts.

The cover passes: 99.8% of the floor shows, and the list "Floor no picture shows" is empty. What stays hidden is thin slivers where tunnel walls lean over the floor. All parts of the cave were compared with the game map again: no shape it draws is lost.

The wall lines were previewed again with the default settings: 14 lines, all along real edges except those named in the handoff.

## Changed in the handoff

- `pool-west`, `pool-east`: `extract water` now shows both pools, and only them. The last report said it found none. They are shallow water, not pits.
- `rock-pillars`: names the two larger free-standing rock masses too, and says that no white shape is a hole in the ground.
- `low-rise`: it is the long rock of F002, which has a closed ledge. The old text said only that it was a low rise.
- `exit-tunnels`: how far the style guide draws the way past an exit.

## Remarks and findings

No feedback, and no open finding for the surveyor.

## Unsure

- **The east pool.** The data says water, the game map shows plain ground, and the last drawing has plain floor there. Which one to follow is for the later roles and the editors.
- **The side tunnel.** The game map leaves it out. It is shown because the data has walkable floor there; whether a player fits through was not checked.
""")
