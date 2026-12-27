import re,json
p="out/drawing.svg";s=open(p).read()
s,n=re.subn(r'(id="wall-tb7847"[^>]* d=")[^"]*',r'\1M1012,1017 C1007,1026 1013,1038 1024,1038 C1035,1038 1041,1026 1036,1017',s);assert n==1
open(p,"w").write(s)
p="out/handoff.json";h={e["id"]:e for e in json.load(open(p))}
def put(i,t,box=None,who=("decorator","reviewer"),**k):
    e=h.setdefault(i,{"id":i});e["for"]=list(who);e["text"]=t;e.update(k)
    if box:e["applies_to"]={"box":box}
put("lift-hall-shaft","The open shaft round the lift is a pit (data-pit, W-12): one closed line round the hall, the landing, the bridge and the ring. compose fills it. The game map draws the hall as one plain floor. Landing, bridge, ring and platform are floor and stay light.")
put("lift-disc","The disc inside the ring is the lift; its floor is not in the pictures. The line round it is the drop when the lift is away; it is open to the north at gate _i9g, where people board. E-10 asks for the label Elevator; the last run had Lift (F003).")
put("open-pits","The area beside the gallery is a hole (data-hole, W-11): walked floor of map 9/6 lies 16 yalms below, seen in 3D, and the walkable floor runs up to the outer edge of the low parapet. compose fills it. Marker map_j lies in it.")
put("open-pit-south","A hole (data-hole), as open-pits: tiled floor of 9/6 below.")
put("open-pit-west","A hole (data-hole), as open-pits; people walk round it on the west side.")
put("drop-hole","The small square is a hole (data-hole) where people drop to the storey below. Its floor is now taken out, as W-11 asks, so marker drop_k at (990, 1185) stands in the hole and not on floor. The game map does not draw it.")
put("stair-stand-west","The lines are the sides of a stair and of a stand about 2 yalms high, with a tall device against the north wall. People go up from the south, x 858 to 870, y 980 to 991, where the lines are open. The flight may be drawn (R-02, F-08).")
put("stair-stand-east","This is now a room behind a door, so the stand and its stair have no lines (W-05: ledges are outside rooms) and no flight (F-08). The game map leaves them out too. svgq drops names four drops of up to 2.1 yalms here for that reason.",who=("decorator","reviewer"))
put("corridor-cut","The corridor goes on west into map 9/6, so its end is open and fades. From about x 896 to 952 it is one flight of stairs, plain floor in the drawing: treads run north to south, y 851 to 877.",[864,848,956,880])
put("gallery-stair","The stairs from map 9/6 climb east along the north wall of the pit, from a landing in its north-west corner, and arrive on the gallery at (1133, 973), open there. Their floor (floor-16) now fills the strip from x 1095 to 1133 on floor-L0, not in context: in context compose cut the hole's outline open. Please draw the treads, north to south, x 1108 to 1133, y 966 to 980: without them the strip looks like a blind alley. From the landing a second flight goes on down south inside the hole; it is left to 9/6. The game map does not show this way.",[1093,964,1136,983])
put("rooms","North-east, east and south-east room are room outlines in interiors, each open at its one door. The south room, the north-west room and the hall behind _i9g are floor with walls: people walk through them, or they have no door. The game map draws the three rooms open to the galleries.",[1030,966,1210,1210],("reviewer",))
put("tool-reports","reach names a way at (1068, 1095), height 16: a wall top over the south hole, not a way. doors names _i9y, a 0.2 yalm object on the north-west stand, no door.",[850,960,1084,1100],("reviewer",))
json.dump(list(h.values()),open(p,"w"),indent=1)
open("out/report.md","w").write("""# Pso'Xja 9/5, run of 2026-12-27, round r0

No remarks and no open findings. The ticket asks for the style guide of today; the places and shapes of the walls are kept.

Changed
- Holes (W-11): the three open areas beside the galleries and the small drop hole are closed lines with `data-hole`. In 3D walked floor of 9/6 lies under the three areas. The drop hole's floor is taken out.
- Pit (W-12): the shaft round the lift is one closed line with `data-pit`. Landing, bridge, ring and platform stay floor.
- Rooms (R-01, R-03): the north-east, east and south-east rooms are room outlines, open at their doors.
- The lines of the stand and stair in the north-east room are gone, as ledges are drawn outside rooms only (W-05).
- Head of the stairs from 9/6 on the east gallery (F002, F004): still open. Its floor is now this map's floor and reaches the west wall, where the landing is. Before, it was faint and ended in the open.
- North corridor: the way past the edge is 32 px long (E-02).
- Round lines are smooth curves; before, compose drew them with corners.
- The style block of the drawing has the values of today.

Left as it was
- The stand in the north-west room keeps its lines: that room is a hall without a door.
- `reach` names a wall top at (1068, 1095) and `doors` a small object, _i9y: neither is a way or a door. `drops` names the stand in the north-east room.

For the others
- The decorator: stairs in the north corridor and at the gallery, and the lift's label (E-10).

Unsure
- Hole or pit for the three areas beside the galleries: a low parapet, about 0.5 yalm, runs along them. The data lets people step over it; nobody has tried it in the game.
- Whether the three rooms should be rooms: they have doors, but the game map draws them open to the galleries.
- The strip of the gallery stairs needs its treads to read as a way down.
""")
