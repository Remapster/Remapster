import json
C,D,R="cartographer","decorator","reviewer"
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
h("trees-removed",[D,R],"All trees are taken out of the field trim: they hid 30% of the walkable floor. The game map draws tree symbols at many of them. Dark spots on the ground in the picture are the marks under trees, not holes.",[200,140,385,362]),
h("covered-way-east",[C,D,R],"A tunnel leads from the field at (330, 219) to a closed basin in the east. The trim cuts the rock and roof off it. The game map shows neither tunnel nor basin, but the data says players reach both. It is a covered way. The straight edges and blank areas in the rock beside it are cuts of the trim, not cliffs.",[329,218,351,239]),
h("covered-way-jugner",[C,D,R],"The way to Jugner Forest [S] climbs the ramp, passes the gatehouse and turns east into a tunnel. The trim cuts the cliff and roof off it. The exit is at about (341, 366); what lies past it is the way on. The blank area north of the tunnel is rock that was cut away. The dark tip at (331, 368) is an end of the tunnel mesh, not a hole in the ground.",[329,354,353,377]),
h("gate-san-doria",[C,D,R],"The gate arch, its doors and the vault behind are removed, since the way to Southern San d'Oria [S] runs under them. The city wall on both sides stands; the wall lines break only at the gate.",[213,183,224,200]),
h("west-gate-closed",[C,D],"The wall across the west side of the field has a large closed double door at (197, 220). The data lists no exit here: draw the wall closed.",[192,208,200,229]),
h("palisade-west",[C,R],"A high palisade with a watchtower behind it stands from cliff to cliff at u = 219. The data still counts the valley west of it as reached, so the trim keeps it as floor. The game map draws this way only to about u = 200. I did not find how players would get past the palisade: please decide whether the valley is drawn, and how far.",[168,276,220,358]),
h("wall-south",[C,R],"Stone walls about 2 yalms or more high form a ruin in the south. The game map draws the long one near v = 357. The ground south of it is floor no path reaches, and the game map draws it as land.",[205,340,272,385]),
h("hilltops-north",[C,R],"The tops behind the northern cliffs, at 80 to 102 yalms, are marked as not floor. The data counts part of them as reached, but the game map ends at the foot of the cliffs. Keep the cliff line on the field's side.",[208,136,346,162]),
h("river-under-hill",[C,D],"The northern stream ends at the hill at (260, 180) and comes out again at (284, 213). There is no walkable way under the hill.",[256,176,290,216]),
h("river-banks",[C],"The preview has only short pieces of line along the river, and waist_yalm 0.5 did not bring the rest. Take the banks from the water in the picture.",[208,154,306,350]),
h("fort-tower",[C,D],"The object at (261, 269) is a stone tower with a battlement, the campaign fort. The data has no room in it. The low lines round it are wooden fences.",[255,263,267,275]),
h("cliff-structure",[C,D],"A small stone structure stands against the cliff, its top at 18 to 20 yalms. I did not see it well in 3D.",[228,318,233,322]),
h("square-north",[D,R],"The game map draws a small square here. The data has only level ground, a lamp and a fence at this spot; the trim removed nothing but trees.",[294,150,306,163]),
],open("out/handoff.json","w"),indent=1)
