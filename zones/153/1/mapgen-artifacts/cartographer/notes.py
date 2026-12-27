import json
B=lambda *b:{"box":list(b)}
D,R=["decorator"],["decorator","reviewer"]
H=[
("hall-drop",R,"A real drop of about 2.5 yalm runs across the way between the middle hall and the south hall. The south-east side is the high one: people drop down to the north-west and cannot climb back here. It needs the red one-way arrow, pointing north-west.",B(866,864,898,908)),
("crossing-drop",R,"A real drop of about 2 to 4 yalm runs across the north crossing. The north-west side is the high one: people drop down to the south-east. It needs the red one-way arrow, pointing south-east.",B(1248,870,1302,922)),
("trees",R,"The closed outline on each island is the foot of a great tree, about 15 yalm wide, that people walk round. It is no hole or pit, so it has no mark. The floor is cut out inside it. A tree landmark there makes sense of it; the game map draws none.",B(486,608,540,660)),
("tree-east",R,"The second great tree, as in the entry trees.",B(990,1126,1048,1180)),
("water-open",R,"The floor is left open where the dark stream and pool lie, for the water. The 3D view shows water there, though the game map does not. The pool lies right in front of the tunnel to map 153/2, so people wade through it. The pond edges are the decorator's.",B(455,583,690,780)),
("water-open-south",R,"The same for the stream and pool of the south hall, in front of the other tunnel to map 153/2.",B(879,975,1082,1210)),
("island-banks",R,"The line round each island is its steep bank. It is left open on purpose where the island joins the land: at the south-east on the west island, at the north-west on the south one.",B(472,602,552,684)),
("platform-ledges",["reviewer"],"The curved lines with one free end, six in all, are the lips of low platforms, about 1.5 yalm high. Each runs out where the ground slopes down and people walk up, so the free ends are meant.",None),
("rock-banks",["reviewer"],"Steep banks of rock beside the platforms, on the shore and in the east chamber are left out of the floor: the wall runs along their foot, though walkable.geojson has floor on them. They rise about 45 degrees behind a step over 1 yalm.",None),
("roots",["reviewer"],"Roots hang over several tunnel mouths, such as at 716,508, 770,562, 1140,1518 and 1521,1131. The height map shows them as steps, but the floor is level under them, so no line is drawn.",None),
("burrow-end",["reviewer"],"The burrow ends at a wall beside the east chamber; rock lies between. Its narrow south tail, about 10 px wide and raised some 4 yalm behind a step, is left out.",B(1318,1262,1350,1324)),
("exit-ends",["reviewer"],"The tunnels go on past both zone lines in the data. Only a short piece past each line is drawn, and it fades out before the tunnel bends.",None)]
out=[]
for i,f,t,a in H:
    e={"id":i,"for":f,"text":t}
    if a:e["applies_to"]=a
    out.append(e)
json.dump(out,open('out/handoff.json','w'),indent=1)
