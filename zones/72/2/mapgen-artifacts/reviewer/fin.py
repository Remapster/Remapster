import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map has every hall, bend and doorway of the data in its place, all ways are open, and the drop at the north end has its ledge and shadow. The south stairs, basins and hall columns add to what the game map shows. One blemish: the two free-standing columns on the low floor under the arches are missing."
d['coverage']['H-7']="arches, ledge round the northern platform and the three basins stand where heights and texture have them; no red arrow is right, as nothing shows a one-way jump; two columns on the low floor are missing (raised)"
d['coverage']['H-8']="great hall, its four columns, east stub and south corridor match texture and game map; the drops listed along the walls are pilasters and mouldings; _20u is the lid in the floor at the open door _20o and needs no opening of its own"
d['new']=[{"role":"decorator","cell":"H-7/b3","box":[990,916,1058,928],"ids":["column-nw","column-ne","column-sw","column-se"],"severity":"low","category":"missing","title":"Two columns on the low floor under the arches are not drawn",
"text":"Two thick columns stand free on the low floor of the north end, one on each side of the northern platform, at about (996, 921) and (1052, 921). The 3D view shows them rising from the floor to the ceiling (./mg view 72 2 --at 1000,880 --yaw 150), and walls.svg traces them as wall-tde62f and wall-t62f72, about 6 px wide. The texture and height maps hardly show them, as the trim cuts them away. The map draws the four columns of the great hall (the ids listed, which stay as they are) but plain floor here. Right would be two more circles in the same style, at these two spots and about 3 px in radius, their true size."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 72/2

One finding, low, for the decorator: two columns on the low floor under the arches are missing. Every cell was looked at.

Unsure of:

- **The ledge at the north end.** It is a sheer drop of about 4.4 yalms, with no stairs or ramp in the data. Whether players can jump down there, and how they get back, cannot be told from the data. The map has a ledge and no red arrow. Someone who knows the place in the game could say whether an arrow belongs there.
- **The south stairs.** The game map ends at the door at (1024, 1088). The data has walkable floor and stairs behind it, up to a closed door, so they are drawn. Whether players get through that door in the game was not checked.
- **"Arrapago Remnants".** The game map prints it as a second line under its title. Here it is a place label at the same spot, clear of the title and "Map #2". It names the whole map, so the editors may prefer it as part of the title.

The checks: reach lists two places that handoffs explain as meant, and both reasons hold. Doors lists only _20u, a lid in the floor. The drops listed are pilasters, mouldings and the posts of the basins.
""")
