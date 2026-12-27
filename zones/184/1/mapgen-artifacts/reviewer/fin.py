import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]=("The map is close to done: halls, corridors, pits, doors, exit and outside line agree with the data and the game map, and all joins are clean. "
 "One thing misleads: the top end of both spiral stairs looks like a second way in from the hall, though it stands 12 yalms above it.")
d["coverage"]["H-11"]="south exit open, treads faint; its sides past the exit are dashed, though only the tower's own vault lies over it as over every corridor, see the finding"
d["coverage"]["E-8"]+="; the jambs are the short stubs lint names, and are meant"
d["coverage"]["F-8"]+="; the 7.9 yalm drop the tool lists here is the vault in the stairs trim"
d["new"]=[
{"role":"cartographer","cell":"F-7/a2","box":[700,1155,708,1201],"ids":["wall-t02a5f","wall-tf0988"],
 "severity":"medium","category":"missing","title":"The top end of both spiral stairs has no line and looks like a way in",
 "text":"At u 704 the last flight of each spiral ends 12 yalms above the hall floor, with no line between them. Foot and top end now look the same, two open ends with faint treads, so a player in the hall cannot tell which one to take and may walk to the wrong one. In the north-west a solid face stands there (3D view from 745,850 to the west); in the south-west it is the edge of the stairs above the way out of the west corridor. W-05 asks for a line at every drop people cannot walk up, and the game map leaves each spiral only one opening, on its east side. Right: a wall line along the top edge, from the core to the ring: in the north-west from 704,851 to 704,889 (wall-t02a5f can run on), in the south-west from 704,1197 to 704,1159 (wall-tf0988 can run on, which also ends the loose end lint names at 704,1197). Leave the feet at v 832 and v 1216 open, and the level hall floor beside the stairs as it is, without a ring round it. In the south-west the line is the edge of the upper level, solid like the ring, and the dashed wall-908 below stays. The passage to map 2 leads on at 12 yalms over the hall, so the line does not shut it for anyone on the stairs; if reach then lists it as shut, say so in a handoff. Also in: F-9, E-7, E-9."},
{"role":"cartographer","cell":"H-11/c4","box":[1004,1428,1044,1474],"ids":["floor-4"],
 "severity":"low","category":"design","title":"The sides of the way past the south exit are dashed",
 "text":"Past the exit to Qufim Island the sides of floor-4 are dashed, while those of the north passage and the basement stairs are solid and fade. Dashes say that something else covers the way (E-02, L-05), but here only the tower's own vault lies over it, as over every corridor on this map. The game map draws two plain lines that fade out. Right: data-covered=\"no\" on floor-4, so that the walls go on solid and fade."}]
json.dump(d,open(p,"w"),indent=1)
n=d["new"][0]; n["box"]=[700,847,708,893]; json.dump(d,open(p,"w"),indent=1)
open("out/report.md","w").write("""# Review r0 of map 184/1, Lower Delkfutt's Tower

All 45 cells looked at. Two findings, both for the cartographer: one medium, one low.

## Unsure of

- **Top ends of the spirals (medium).** W-05 wants a line at the 12 yalm drop, E-01 wants a passage open. I put W-05 first: the passage runs on over the hall, not at its floor, and without the line the top end looks like the foot. The editors may want another sign for a passage that leaves on a higher level.
- **South exit (low).** The way is roofed, but so is the whole tower. I read "covered" in E-02 as covered by something other than the building itself.

## Judged and left as it is

- The four pits have the water colour. The game map fills them so, though the brief says plain ground.
- The faint line round the tower comes from the game map only; the data has no shape for it.
- The west corridor meets the south-west ring at a solid line. That line is the edge of the stairs above, and the dashed line shows the way below. It is right by F-07, but a player may need a second look.
- The level quarter beside each spiral follows the data; the game map closes the ring there.
- The other drops the tool lists are vaults and cut stairs in the trims, not edges people meet.
""")
