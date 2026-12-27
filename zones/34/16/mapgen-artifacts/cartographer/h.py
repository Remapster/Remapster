import json
D=["decorator","reviewer"];RV=["reviewer"]
def e(i,f,t,b=None,**k):
    d={"id":i,"for":f,"text":t}
    if b:d["applies_to"]={"box":b}
    d.update(k);return d
H=[
e("tower-shafts",D,"All five towers: the middle chamber is drawn as plain floor, as on the game map. In 3D there is an open shaft round a square ring there, but the data has invisible floor across it that counts as walkable, so it is not marked as a pit. The machine in the middle can be a landmark: centres (1024,576), (512,960), (1536,960), (768,1536), (1280,1536). The ring, about 1.4 yalm high with ramps on four sides, has no ledge.",[995,547,1053,605]),
e("tower-false-doors",RV,"The two alcoves beside each tower chamber are closed towards that chamber, as on the game map. The walkable data runs through, but 3D views of the north and west towers show blank walls and shut doors there; the other three towers are drawn the same way by their matching floor.",[960,560,1000,592]),
e("tower-link-doors",RV,"The way from the link corridor into the tower chamber is drawn open in all five towers, as the game map and the walkable data have it. In the 3D model a door stands shut there in the north tower (1024,608) and the south-east tower (1280,1504), and none in the west, east and south-west towers. Neither door is in the brief's list.",[1014,600,1034,616]),
e("one-warp-chamber",RV,"The game map draws a hexagonal chamber on both sides of each tower. The data has floor for one only, so one is drawn and the other side ends at a closed stub: north tower (1120,576), west (512,864), east (1536,1056), south-west (672,1536), south-east (1184,1536)."),
e("south-chambers",RV,"The two small chambers the game map draws at about (1003,1324) and (1043,1324) are left out: the data has no floor there. The same goes for similar small chambers it draws beside the west and east chambers.",[990,1310,1058,1340]),
e("lower-south-hall",D,"The hall below the balcony, with a round chamber on each side, is not on the game map. It lies 6 yalm under the balcony at (1024,1412) and no walkway leads to it, so the drawing shows it cut off. I did not confirm whether players can drop from the balcony; no arrow is asked for.",[944,1392,1104,1440],meant=True),
e("balcony-under",RV,"The floor under the balcony's lip runs on for only 2 to 3 px. The covered wall there is left out, as there is no room for its dashes beside the rim.",[1010,1402,1038,1422]),
e("no-exits",RV,"The brief lists no exits or passages, so svgq reach has no start and calls the whole palace an island. That is expected.",[416,480,1632,1632],meant=True),
e("central-south-end",["surveyor","reviewer"],"The central corridor ends at (1024,1146) at a large door with a crystal on it, unlike the false doors elsewhere. No exit, passage or door is listed there, so the wall is closed. If it is a way out, the wall has to be opened.",[1014,1136,1034,1150]),
e("central-stairs",["decorator"],"Two flights of steps in the central corridor, going down to the south, at about y 1081 to 1093 and y 1107 to 1119, between x 1017 and 1031. The floor there is plain in the drawing.",[1017,1078,1031,1122]),
e("chamber-ledges",D,"The free lines inside the west, east and south chambers are ledges beside ramps and the raised walk (0 to 6 and 4 to 6 yalm). Their open ends are where the ramps start; the small closed shapes beside the round cells are solid pillars."),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 34/16 Grand Palace of Hu'Xzoi, r0

First round: no remarks and no findings to answer.

## What I did
- The palace is built from repeated pieces, so I measured each kind once from the traced lines, the texture and the walkable floor, and placed it at each spot (`scratch/build.py`). Whole px, built walls, one floor per area.
- Compared with the walkable floor, nothing is drawn where there is none. What is left out is thin door sills, up to 12 px long.
- All 27 doors have an opening.
- Everything is floor with walls: the data keeps no room apart.
- Traced lines are broken in many places, so most walls are new lines beside them. Where `svgq traced adopt` found a match, the traced id is kept.

## Moved or left out on purpose
- Link corridors are straight; door frames and small bulges in them are left out.
- The game map's second hexagon at each tower and its small chambers near (1003,1324) and (1043,1324): no floor in the data.
- The central corridor and the hall under the balcony are drawn although the game map leaves them out: the data has them as walkable.
- The tower shafts are plain floor, not pits.
- The covered wall under the balcony's lip.

## What the checks still list
- lint: 10 loose ends, all ramp ledges that end where the ramp starts; 14 stubs, all 2 px door jambs.
- reach: no exits in the brief, so all is an island; the hall under the balcony is a second one.
- drops: 31, and 14 more near a drawn line, at tower machines, gaps in the warp chamber plates and pedestals in alcoves. By their positions none needs a ledge; I did not view each in 3D.

## Unsure
- The door with a crystal at the south end of the central corridor (1024,1146): closed here, perhaps a way out.
- The doors into the north and south-east tower chambers: shut in the 3D model, drawn open after the game map.
- Whether players can drop from the balcony to the hall below.
""")
