import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"J-11":"chamber with its two pits and the way between them open, as on the game map","K-11":"closed east end of the chamber, clean"})
d['coverage']['I-7']="north-east tunnel and doorway _jrh open; passage _1ro runs west and fades, its sides dashed where four others are solid (low)"
d['coverage']['G-10']="chamber with passage _1ru open to the west and fading; its sides dashed where four others are solid (low)"
d['summary']="The map is complete and true to the data: all tunnels, chambers, bridges, ledges and the ramp are there and open, and the chasm reads as a drop. One patch of wrong tone at the chasm is for compose; the only other point is a small difference in how the passages are drawn."
d['new']=[
{"role":"compose","cell":"H-8/d3","box":[1038,1039,1081,1126],"ids":["tone.L0.b1"],"severity":"medium","category":"wrong","title":"Lower ledges and bridge are lighter than the higher ramp, with hard edges",
"text":"The west ledge from the foot of the ramp, the bridge at y 1120 and part of the east ledge have a lighter tone than the floor round them. They lie at about 25 to 32 yalm, among the lowest floor of the map, while the ramp above them, up to about 46 yalm, has the plain tone. So the climb reads the wrong way round. The patch ends in hard edges on floor without a step: across the tunnel near (1039, 1116), along the east ledge at x 1080 from y 1096 to 1120, and across the ramp near (1054, 1042). Right: ledges, bridge and tunnel in the one plain tone of the main floor (30 yalm), and the ramp going lighter towards the north-east tunnel (H-01, H-02). Also in: H-9."},
{"role":"cartographer","cell":"I-7/d1","box":[1180,850,1216,878],"ids":["floor-7","floor-6"],"severity":"low","category":"design","title":"Two of the six passages have dashed sides, the others solid",
"text":"The ways past _1ro (floor-7) and _1ru (floor-6) have dashed sides, those past _1rn, _1rg, _1rd and _1rs solid ones. Seen from above with the whole zone, _1ro, _1ru, _1rn and _1rg are the same kind of rock tunnel, with nothing more over one than over another. A player would look for a difference that is not there. Right: one look for all six (Z-01); data-covered=\"no\" on floor-7 and floor-6 gives them the solid sides of the others. Also in: G-10."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 63/9 (Lebros Cavern)

All 28 cells looked at. Two findings: one medium for compose (tone at the chasm), one low for the cartographer (sides of two passages). Nothing sends the map back to a role.

## Checked and fine

- The ten doors that `svgq.py doors` reports are narrows of the rock. The walls stand on both sides and the way is open at each.
- The drops that `measure.py` lists at the five small chambers are the rims of pools people walk over. The game map draws nothing there. The others are at most 3.3 yalm and lie along the rock's edge or at rocks; none was looked at one by one in 3D.
- The chasm as pits is right: the data has lava about 27 yalm under the ledges. The game map draws it as open floor.

## Unsure

- Whether the editors want the lava pools of the small chambers seen. They are plain floor now, as on the game map.
- The passages: _1rd and _1rs were not looked at from above, only the other four. If the editors prefer dashed sides, all six should have them.
- The cause of the wrong tone at the chasm was not looked for; only the picture and the heights were compared.
""")
