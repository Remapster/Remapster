import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map is sound: every way of the data is drawn and open, the outlines follow the data and keep the look of the game map, and the three passages and the exit fade out as they should. "
 "What is missing is the height: 50 yalm of climb show in one single tone. Two small things besides: the exit arrow points past its name, and four thick stone columns in the big hall are left out.")
d['new']=[
{"role":"cartographer","cell":"E-10/d3","box":[644,1273,713,1373],"ids":["floor-1"],"severity":"medium","category":"design",
 "title":"The floor has one tone from -34 to 16 yalm",
 "text":"The big hall lies at about -34 yalm, the round cave at -11, the tunnel by the passage to 68/3 at -5 and the tunnel to the exit at 16, yet all have the same colour in map.svg: #eac883 at (1340, 810), (995, 1110) and (672, 1310). The map holds one tone shape, tone.L0.b0, white, over the whole of floor-1. H-01 wants higher floor lighter than the main floor, and H-02 a long ramp that goes from shade to shade. By `mg tone 68/7` the main floor is -33.33 and one step is 15 yalm, so the round cave should be about one step lighter and the exit tunnel three. Right looks like this: the hall plain or darker, and the sloping tunnel in H-8 and the steep one in E-11 and E-10 each going lighter shade by shade up to the exit. I could not see the cause. Two things to try: other points with `mg tone`, with the main floor nearer the middle heights, so that the hall gets darker; or floor-1 divided at the slopes, as it is one shape for the whole map. If neither changes the finished map, say so in your reply; then it is for compose. Also in: G-8, H-8, G-9, H-9, F-10, G-10, E-11, F-11."},
{"role":"decorator","cell":"F-10/b1","box":[752,1228,783,1270],"ids":["exit.zone_line:z1w6"],"severity":"low","category":"design",
 "title":"The exit arrow points past its name",
 "text":"The arrow to Wajaom Woodlands leans to the right at -55 degrees, and its tip at about (782, 1228) is already to the right of the name, which ends at x 769. It points at empty paper beside the round cave, not at the name, as the arrows in E-05 do. Starting it at the end of the drawn way is right, and so is not having it level. Turned to about straight up from (748, 1276), and a little shorter if needed, its tip would end just under the last letters of the name. The tunnel in the data bends north there as well. Keep the tip clear of the text, which ends at y 1211, and of the grid line at y 1216."},
{"role":"cartographer","cell":"K-6/c3","box":[1407,791,1417,801],"ids":["floor-1"],"severity":"low","category":"missing",
 "title":"Four thick stone columns in the big hall are left out",
 "text":"The handoffs give the columns as 8 px wide or less. Measured in the height map, the four in the big hall are 8 to 10 px, 5 to 6 yalm, across at the foot: (1407 to 1417, 796), (1260 to 1269, 857), (1279 to 1287, 869), (1356 to 1366, 867). That is about 20 to 30 square yalms each, over the 9 square yalms up to which W-08 leaves a hole round a post out, and in the 3D view they are solid masonry towers that a player walks round. W-01 has a thin line for just such small closed outlines. Right would be one small closed wall round each of these four, with the floor cut out inside and no hole or pit mark. The six thin ones in the north-east cave are rightly left out. The game map draws none of the ten, so if you hold that this decides it, say so. Also in: J-7, K-7."}]
c=d['coverage']
c['K-6']+="; the thick column at (1412, 796) has no outline (finding)"
c['J-7']+="; two thick columns at (1264, 857) and (1283, 869) have no outline (finding in K-6)"
c['K-7']+="; the column at (1361, 867) has no outline (finding in K-6)"
c['J-6']+="; the mound at (1312, 830) is a slope, no ledge needed"
c['E-10']+="; same tone as the hall 50 yalm below (finding)"
c['L-6']+="; the drops reported here are the thin columns, rightly without a line"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 68/7, Aydeewa Subterrane

The map is sound: all ways are drawn and open, and it reads like the game map with the three passages added. There are three findings: one medium, two low.

## What I am unsure of

- **One tone for all heights** (medium, cartographer). The floor runs from -34 to 16 yalm and has one colour everywhere. I saw this in the finished map and in its tone layer, but I do not know the cause. It may be compose and not the points the cartographer can set.
- **The four thick columns** (low, cartographer). By their size W-08 speaks for an outline. The game map draws none, and what is shown comes from the game map (M-03). An editor may well prefer to leave them out.
- **The round cave at (832, 1248)**: no finding. The data flags water there and has no walkable floor in the middle. In the 3D view the ground is much darker than its rim, with reeds round it, so it could be a shallow pool whose surface the view does not show. The game map draws plain ground, and S-01 draws water only where the game map has it, so the map is right by the style guide. Somebody who knows the place in the game could settle it.

## Drops with no line

`measure.py drops` lists 13. Most are the foot of columns or narrow folds at the cave wall. The one at (1181, 823) is 1.4 yalm high on the west side only; beside it, at x 1184 and 1187, the ground rises without a step. The shelf in the small cave (H-8) steps up 1 to 2 yalm in places, but is walked up elsewhere. I asked for no ledge at either.
""")
