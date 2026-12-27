import json
p='out/review-delta.json'; d=json.load(open(p))
d['new']=[{"role":"compose","cell":"H-7/c2","box":[973,797,1075,944],"ids":["wall-9","wall-10","floor-5","wall-t15504"],"severity":"medium","category":"readability",
"title":"The open top of the deck stairs reads as a way onto the landing",
"text":"For the editors to decide. The stairs from the corridor climb north to the Main Deck (223/0); their top step (3.1 yalm) lies over the south edge of the landing (-2.0). In 3D the landing ends there at a solid wall, and nobody gets from it to these stairs. On the map wall-9 and wall-10 end open at y 869 on floor of the same tone, and the landing's wall (wall-t15504, y 891) shows only as dashes, so it looks as if one walks straight from the landing down to the corridor. The real way is through the side rooms. The drawing follows the rules (E-01: open at a passage; F-07: dashed below), so no role can close it by itself. What would read right: a solid line across the stairs at the landing's edge, x 973 to 1075, as an exception to E-01 on this map, or another sign that the flight leaves the map there. Until that is decided nothing is to be changed."}]
d['remarks']={"decorator:no-sea":"followed"}
json.dump(d,open(p,'w'),indent=1)
