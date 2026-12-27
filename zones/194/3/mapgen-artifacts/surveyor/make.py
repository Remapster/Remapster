import json
dev=[[245.5,245.5,249.2,249.2],[278.8,245.5,282.5,249.2],[245.5,278.8,249.2,282.5],[278.8,278.8,282.5,282.5],[262.3,227.9,265.7,231.3],[262.3,296.9,265.7,300.1]]
inner=[[246,246,248.3,248.3],[279.7,246,282,248.3],[246,279.7,248.3,282],[279.7,279.7,282,282],[263.05,228.4,264.95,230.4],[263.05,297.6,264.95,299.6]]
m=lambda **k:dict({"source":"main"},**k)
ring=["iseki_p16","iseki_roa_p1","iseki_roa_p2","iseki_roa_p3","iseki_roa_p4","fk_tub1","cw_tuab_brc1"]
nf=[{"op":"notfloor","names":ring,"h":[3.9,14],"why":"wall cornices and pilaster caps of the ring, chambers and corridors, 4 yalm and more up the wall: nobody gets there"},
 {"op":"notfloor","box":[287.5,229.5,304.5,240.2],"h":[35.5,38.5],"why":"wall cornice of the entrance hall, 4 yalm over its floor"},
 {"op":"notfloor","box":[306.5,258.5,317.5,269.5],"h":[4.5,18],"why":"masonry hanging from the vault of the round room"}]
nf+=[{"op":"notfloor","box":b,"h":[3.0,4.2],"why":"top of the round stone on the magic device's platform"} for b in dev]
nf+=[{"op":"notfloor","box":b,"h":[-0.3,0.4],"why":"sealed inside the solid platform of a magic device; the platform's top, 2.5 yalm up, is the floor here and shows"} for b in inner]
nf+=[{"op":"notfloor","box":[311,263,313,265],"h":[-1.1,-0.4],"why":"sealed inside the stone dome of the round room"}]
T=[{"name":"stairway","why":"the way in from East Sarutabaruta: the hall, and the long stairs down to the ring's west side, whole, where they lie over the ring's east side and the room at I-8",
 "target":[m(level=1,box=[273,259,298.5,266.5],h=[9,23]),m(level=0,box=[287,230,305,260],h=[20,34]),m(level=0,box=[252,262,274,266],h=[0,12])],
 "ops":[{"op":"cut","above":3,"why":"vaults over the hall and the stairs"},{"op":"drop","names":["iseki_p16", "iseki_roa_p1", "iseki_roa_p2", "iseki_roa_p3", "iseki_roa_p4", "fk_tub1", "isk_hsr3", "m_jikken_p1", "m_jikken_p2", "m_jikken_p3", "m_jikken_p4", "m_jikken_t1", "mj_gate001", "madouki03", "madouki03p01", "_madouki01", "madouki02", "madoukyu01", "tbr_fake_p01", "mj_gate_p01", "mj_lvr01"],"why":"the ring, chambers, corridors and round room below, with their vaults: the ruins trim shows them"}]},
 {"name":"ruins","why":"the ring, its chambers and the way under the stairs to the round room",
 "target":[m(level=0)]+[m(level=1,box=b,h=[2.2,2.8]) for b in dev]+[m(level=1,box=[309.5,261.5,314.5,266.5],h=[2.2,3.5])],
 "ops":[{"op":"cut","above":3,"why":"vaults and ceilings, and the stairs where they lie over the ring and the room at I-8: the stairway trim shows those"}]+nf}]
json.dump({"format":"remapster-trim/2","trims":T},open("out/trim.json","w"),indent=1)
