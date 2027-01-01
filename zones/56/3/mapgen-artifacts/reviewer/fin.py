import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map has both changes this run was for: the deck without stairs in the third store room has its line at full strength, and the four red arrows at the terraces are gone with their ledges whole. Every way is open and nothing that was settled got lost. One blemish is left: two of the gates to 56/1 have solid sides where all other gates have dashed ones."
d["remarks"]={
"cartographer:ticket-2026-12-31":"followed: ledge-t8a7b4 has no data-unreached in drawing.svg and is as strong as the lines of the four other decks in map.svg",
"decorator:no-drop-terraces":"followed: no red arrow is left anywhere on the map, and the four terrace ledges run from wall to bridge without a gap"}
d["new"]=[{"role":"cartographer","cell":"H-7/c1","box":[1020,854,1060,873],"ids":["floor-15","floor-14"],"severity":"low","category":"design",
"title":"The ways past the gates _1k4 and _1k2 have solid sides",
"text":"The brief's table of passages has a door at both: _1k4 at (1024,864) and _1k2 at (1280,736). In 3D (mg view --of zone from (1008,864), yaw 90, and from (1300,736), yaw 270) the same kind of rock gate fills the tunnel there as at _1k3 (928,832). Under a gate the sides of the way past are dashed (E-02), as they are at the seven other passages. These two are not in the brief's table of doors, which is probably why compose leaves them solid; for _1kb, the same case, floor-12 has data-covered=\"yes\". Right looks like this: floor-15 and floor-14 have data-covered=\"yes\" too, and nothing else changes. Also in: J-6."}]
d["changes"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
c=d["coverage"]
c["H-7"]+=" The sides past _1k4 are solid, unlike those of the other gates: raised."
c["J-6"]+=" The sides past _1k2 are solid, unlike those of the other gates: raised with H-7."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(c), d["new"][0]["ids"])
