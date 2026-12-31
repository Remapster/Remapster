import json
d={"format":"remapster-review-delta/1",
"summary":"The map is the approved original without what this zone lacks: the 16 rooms, their names and the four exits are gone, and the walls run on closed where they were. Nothing else moved, and every way still joins. One low question for the editors: the way out to Southern San d'Oria in Eastgate has no name.",
"remarks":{},
"coverage":{
"S1":"Manor room, name and leader gone; wall-17 closes the path at the shut double door (seen in 3D). Its two free ends meet the lawn's edges, as on the original.",
"S2":"Room gone; wall-t75d5f runs straight behind the balcony, no gap at the old door.",
"S3":"Three rooms gone; the outer wall is closed and unbroken along all three balconies, which stand in the height map.",
"S4":"Tavern and its name gone; wall-45 closes the balcony's back and joins at both ends. The balcony is still in the height map.",
"S5":"Residential exit closed in one line with the gate's sides, no arrow or name left. The game's unseen wall is about 5 px further out, too shallow a nook to draw (W-07).",
"S6":"Room gone; the wall is straight and closed behind the balcony.",
"S7":"Guild and Sundries gone with their names. The landing, stairs and arch still stand in 3D; its south corner is closed by wall-t6e882. wall-16's free end is the wall between two flights, as on the original.",
"S8":"Grocery and the house at F-9 gone; street walls closed behind both balconies, the covered stair at E-8 untouched.",
"S9":"Chateau way closed by wall-48 at y 935, where the unseen wall stands; nothing drawn north of it. The two raised corners are closed as on the original, so reach's two islands are right.",
"S10":"Both shops and names gone; the wall is one straight closed line behind the balcony.",
"S11":"Room gone; wall-5 runs on closed and meets wall-t1370b.",
"S12":"Both houses gone; wall-tba93c closed, balcony edge unchanged.",
"S13":"West Ronfaure gate closed between its two piers, beside the unseen wall; curved way, arrow and name gone.",
"S14":"East Ronfaure gate closed the same way; curved way, arrow and name gone.",
"S15":"Stables' name and leader gone, gold shape kept (N-15). The new floor is inside the house behind a shut door, so rightly not drawn; the two objects of place 18 are too small to draw.",
"whole":"Same ways, walls, lawns, stairs and landmarks as the original; the texture shows no new road, building or barrier. Floor of the data past the four gates is behind unseen walls and rightly left out. No exit arrows here. The labels the tools flag stand where the original has them. The drops they list are 187: I read the list and looked at the tallest and longest, which are tree crowns, arches over the street, a low wall along the houses at M-5 and the pedestals and counter at I-9; none is a missing ledge, and none is at a listed place."},
"new":[{"role":"data","cell":"K-10/d2","box":[1445,1255,1488,1290],"ids":[],"severity":"low","category":"missing",
"title":"The way out to Southern San d'Oria has no name",
"text":"brief.md lists one exit of this zone: to Southern San d'Oria (230), at about (1458, 1271) in Eastgate, set by hand, with the marker dynamis_threshold at (1466, 1271). The map shows nothing there, and exits.json has no label for it. N-02 gives a teleport to another zone that zone's name, small and pale (type door), and names the brief's table of exits as the source; the battlefield page leaves starting points unnamed, and this spot may be one. For the editors to decide: if N-02 counts for a Dynamis threshold, the data needs a label here, clear of the word Eastgate. If not, the map is right as it is."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 294/0, Dynamis - San d'Oria [D]

An alternate of 230/0. I looked at the 15 spots, the whole map beside its original, and the walk. No finding for a role; one low question for the editors.

## Routes

There is no open exit in a wall, so the walk starts at the threshold in Eastgate.

- Eastgate to Cavalry Way (K-10, K-9, L-9): by the covered way with the dashes, as on the original. Clear.
- Cavalry Way to Lion Square and the closed Residential gate (K-8, K-7, L-6, M-5, M-4): the way ends at a plain wall. Clear.
- Cavalry Way round Squire Alley to Lion Square (L-8, M-8, M-7, L-6): balcony edges read as ledges, the old doors are closed. Clear.
- Cavalry Way to Victory Square and the closed Chateau gate (K-9, J-9, I-8, I-7): ends at wall-48. Clear.
- Victory Square to the stables' yard (H-10, J-10, I-11): both side ways open; the stables have no name and no door. Clear.
- Victory Square to Pikeman's Way and Westgate (H-9, G-9, G-10): the closed gate reads as wall. Clear.
- Pikeman's Way round Watchdog Alley to the garden (G-8, G-7, F-6, E-7): clear.
- Pikeman's Way to the old guild's landing and the closed manor (F-8, E-8, D-8, D-7, C-6, B-6): clear. The manor's path ends at a shut door.

## Unsure

- Whether the way out to Southern San d'Oria should have a small name (N-02), or is a starting point without one. Raised as low, for the editors.
- The balconies (cartographer's handoff `balconies`): they stand in the height map and match the original, so I raise nothing. Whether balconies nobody can get onto should stay is for the editors. I did not try to find a way up myself.
- `svgq.py drops` lists 187 drops with no line. I cropped the largest ones and those at M-5, L-7, G-8 and D-7, not all 187.
- The zone has no game map, so landmarks and names could only be held against the original.
""")
