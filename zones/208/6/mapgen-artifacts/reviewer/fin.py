import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and easy to read: every way is open, the walls join and follow the data, and both exits are named and point the right way. The sand pit, the three raised corridor mouths and the closed dark corridors match the data and the 3D view. One low finding: the high floor in the east has no lighter tone."
d['coverage'].update({
"K-10":"corridor opens into the built hall, natural and built walls meet cleanly, as on the game map; the hall's floor has no height tone, see the finding",
"K-11":"hall fades out past the exit line z5sg, walls straight and tapered",
"K-12":"exit arrow points south from the end of the way, clear of lines; its label below is clear too"})
d['new']=[{"role":"cartographer","cell":"K-10/c3","box":[1382,1130,1434,1408],"ids":["floor-5","floor-1"],"severity":"low","category":"design",
"title":"The high floor at the exit hall has no lighter tone",
"text":"H-01 and H-02 want higher floor lighter. The way from the crossing to the exit hall climbs from about -2 to 16 yalm, but its tone stays that of the main floor all the way: the corridor top at (1410, 1210) has the same colour as the crossing (#eac883), and floor-5 is plain laid floor (#f1daa4). The low end of the north-west tunnel, about as far below the main floor (-1.13) as the hall is above it, does get a darker step. Right would be a lighter step on the hall and the top of the corridor. mg tone shows the highest point at 58.87, far above the map's highest floor (21.2); a lower one set with --highest may do it. mg tone also gives one step as 15 yalm, and the hall lies about 17 above the main floor, so if setting the point changes nothing, it is for compose. Also in: K-9, K-11."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 208/6, Quicksand Caves

All 29 cells looked at. One finding, low: the high floor at the exit hall has no lighter tone.

What I am unsure of:

- **Height tone.** The hall lies about 17 yalm above the main floor and one step of tone is 15, yet it gets none, while the low tunnel end gets a darker one. It may be a matter of the three heights (cartographer) or of compose.
- **Strip west of the sand pit** (E-7). It is steep rock in 3D, and the game map's wall runs nearer to the ledge. The walkable data has floor there, so I left it as drawn.
- **Root pillars** (H-7, H-10). The game map does not draw them, and the walkable data has floor under them. I looked at the north one in 3D: a big rock with a thick column. I took both as fine; an editor may prefer to leave them out.
- **Trap floor in the sand pit.** It is plain floor by R-07, so nothing on the map says that people fall through here into the north-west tunnel.

Lines the tools print and that are no fault: the two loose ends are the open ends of the rims at the corridor mouths; door _5sl is the trap floor, and the line through it is the dashed tunnel below; the drops with no line that I followed up are rocks or the foot of a cave wall. I did not check each of the 81 one by one.
""")
