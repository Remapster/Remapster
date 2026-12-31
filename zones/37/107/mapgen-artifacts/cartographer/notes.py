import json
A=["decorator","reviewer"]
H=[]
def h(i,f,t,b,m=False):
    e={"id":i,"for":f,"text":t,"applies_to":{"box":b}}
    if m: e["meant"]=True
    H.append(e)
h("no-exit",A,"The whole map is one closed arena. The data has no exit; people arrive on the east platform from map 37/106 and nothing leads out of the walls. So the rim has no opening, and the one large island in the reach report is the map itself.",[768,636,1280,1379],True)
for s,dx in(("west",0),("east",320)):
    h(f"{s}-bays",A,f"The four outer bays of the {s} chamber are closed off by the pillars and the shaft. They are the lower, sloping part of the chamber's wall, which the data counts as floor. Judged from the 3D view, nobody gets onto them; not tried in the game. Drawn as plain floor with full lines, as they are small and share their lines with the shaft.",[773+dx,1288,955+dx,1406],True)
    h(f"{s}-doorway",["reviewer"],"The opening is 28 px wide, 850 to 878 in the west and 1170 to 1198 in the east. The game's box for door _116 is 46 px, but its ends lie inside the piers; the floor data and the 3D view show the narrower way. The doors report calls this a wall through the west door; it is meant (R-06).",[832+dx,1120,896+dx,1144])
    h(f"{s}-shaft",["reviewer","editor"],"The dark shaft round the platform is drawn as a pit. "+("Under it is only a dark funnel." if not dx else "Under it one sees the platform of the storey below, on another map. It is a pit and no hole because rails line the walkway and because both chambers have the same shape (T-07). The inner edge of the two bays beside the walkway has no rail, so whether people can fall in there is not known. If they can and walk on below, the mark must become data-hole.")+" The platform is a full disc, though its middle looks open: the floor data runs across it.",[804+dx,1263,924+dx,1379])
h("ramps",A,"Between the two ledges on each side a smooth ramp goes from the upper ground (-80) down to the arena (-84). It has no steps: plain floor, no stairs. The ledges end where the drop falls under half a yalm. The data has unseen walls along all four that stop people both ways, so they need no one-way arrow.",[768,956,1280,1004])
h("arena-dip",A,"The middle of the arena lies 0.8 yalm lower, with sloping corners. The drop is under 1 yalm, so it has no line; the traced lines there are left out on purpose.",[926,714,1122,910])
h("pillars",["decorator"],"Eight round pillars, 16 px across, stand round the middle of the arena at (992,716), (1056,716), (928,780), (928,844), (1120,780), (1120,844), (992,908), (1056,908). They are too small for a wall outline (W-08); as landmarks they would help.",[920,708,1128,916])
h("map-marker",["decorator"],"The marker map_to_g at (1139,1383) lies in a closed outer bay of the east chamber. It is inside drawn floor, but people arrive on the platform at (1184,1324).",[1122,1353,1178,1406])
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Temenos 37/107, round r0

No remarks and no findings were open.

## Drawn
- One closed arena, two corridors and two chambers of the same shape, all with built walls. The east chamber is the west one moved by 320 px.
- Four ledges, with a ramp between each pair. The data's four unseen walls run along them.
- Each chamber: a walkway between two rails to a full round platform, with the shaft round it as a pit.

## Moved or left out on purpose
- The 0.8 yalm step round the middle of the arena and the eight pillars have no line.
- The 4 px bulges in the walls north of the doorways are straightened.
- Traced lines of door leaves, struts and rooms below are left out.
- The doorways are 28 px wide, the true way through, and not the 46 px of the door's box.

## Unsure
- East shaft: a pit or a hole. One sees the storey below through it, and nobody has tried whether people can fall in.
- The outer bays of both chambers: the data calls them floor. I judge from the 3D view that nobody reaches the four behind the pillars.
""")
