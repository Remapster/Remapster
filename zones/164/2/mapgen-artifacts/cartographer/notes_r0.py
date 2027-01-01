import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['cave-platform-drawn']['text']="The platform is floor-L1 with the ledge round its free edge, with the notch beside the ladder at (1171,1049) (platform-notch). It stands about 3.5 yalm over the cave floor, which goes on under it. Only the planks are laid floor; the rock behind them, up to the cave wall and the tunnel, is natural floor (floor-16). The edge between planks and rock, (1183,1043) to (1179,1052) to (1169,1057), is level and has no line on purpose. The hole in the planks on the texture map is only where the picture is cut away: in 3D they are whole. People get up by the ladder at the notch."
d['cave-platform-drawn']['applies_to']['box']=[1160,1032,1196,1068]
d['shared-cell-walls']['text']="Neighbouring cells stand 2 to 4 px apart in the data. They share one wall line here, as on the game map, so a cell's edge can lie 2 px off. The two small cells at (975,945) and (881,1039) share the corridor's wall (two-cells-one-wall), so there the cell's edge lies 4 px off."
h.append({"id":"gate-ways-sides","for":["reviewer","editor"],"applies_to":{"box":[854,660,938,1250]},"text":"The ways past the gates at (832,992) and (992,1214) have dashed sides (gate-ways-covered). The ways past the gates _4kx (928,704) and _4kv (864,1215) keep solid sides: the remark does not name them, but in 3D a gate stands across each of these too. Should they be dashed as well (E-02)?"})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
t=t.replace("No remarks and no findings were open.","This first part and \"Round r1\" are from the run of 2026-12-27. The newest run is at the end.",1)
t=t.rstrip()+"""

# Run of 2026-12-31, round r0

Four remarks were new; all four are carried out as written. No findings were open. Nothing else was changed.

- gate-ways-covered: floor-9 and floor-13 have `data-covered="yes"`; the preview shows their sides dashed. Shapes and open ends are as they were.
- gate-hall-corners: the two corners at the gate in the south hall and the two in the north hall are slanted, walls and floor. The openings stay x 986 to 998.
- two-cells-one-wall: the north-east cell ends on the corridor wall at x 986, the south-west cell on the one at x 870. Their own walls there are gone; the doorways are as they were.
- platform-notch: the ledge has the six points with the notch, and only the planks are laid floor. The ground behind them is natural floor, one piece with the tunnel (floor-16).

**Unsure**
- The ways past the gates _4kx (928,704) and _4kv (864,1215) keep solid sides, as the remark names only the other two. In 3D a gate stands across each of them too, so E-02 may ask for dashes there. An editor or the reviewer should decide.

**Checks.** `svgq.py finish` finds the exit and the ways open. Its doors and drops are not clean. The ten stubs are the door posts of the cave mouths, which were there before. I did not go through each door and drop it lists again; those at the changed places are no mistake (gates left open, and the planks' cut-away on the height map).
"""
open(p,'w').write(t)
