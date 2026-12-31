import json
W=[193,351,239,393]; E=[273,351,319,393]
b=["cartographer","reviewer"]
L=[
("teleporter-floor",b,"In both teleporter chambers the way out to the ring and the round floor inside the ring have no picture: the data has floor there (81 to 82.4 yalm, level 1), the 3D geometry shows only the two railings and the ring. In the texture map one looks through into the dark shaft. Take the shape from walkable.floor-L1.png. It is real floor: people arrive at and leave from the ring.",{"box":[210,351,224,380]}),
("teleporter-floor-east",b,"The same as teleporter-floor, in the east chamber.",{"box":[290,351,304,380]}),
("shaft-planes",b,"The floor data has a flat plane at 60 yalms in the west shaft and at 76 in the east one. Nothing is drawn on either, and the trim marks them as not floor. The brief counts them as level 0 there. Not certain: the data says players get to them, which looks like a fall over the edge.",{"box":[198,350,314,392]}),
("chamber-outline",b,"The wall lines leave out the outer wall of the west chamber. Its corners in map units, read off the texture map: 207,352; 203,352; 193,369; 206,392; 226,392; 239,369; 229,352; 225,352. The sloping ledge inside it (78 to 80 yalm) is in the floor data and ends at the drop into the shaft.",{"box":W}),
("chamber-outline-east",b,"The east chamber has the same outline as the west one, 80 map units further east, and its wall lines are missing too.",{"box":E}),
("closed-middle-door",b,"Between the west and the east wing stand two closed door leaves back to back (meshes 0:5098 and 0:5099). They are not in the list of doors. The floor data runs on under them. The cut takes them away above the floor, so the texture map does not show that the way is shut.",{"box":[252,275,260,291]}),
("blind-doors",b,"The arches at the sides of both wings hold closed door leaves (mesh door01) that are not in the list of doors either, and no floor lies behind them: 176,283; 192,294; 240,294; 205,307; 227,307, and in the east wing 272,294; 320,294; 285,307; 307,307; 336,283.",{"box":[175,275,337,313]}),
("open-doorways",b,"The preview has short lines across four doorways that are open or have a door that opens: 216,243; 296,243; 216,323; 296,323. They are the edges of the arches' thresholds, not walls. The one at 296,323 is the door _111.",{"box":[208,239,304,325]}),
("removed-shapes",["reviewer"],"There is no game map to compare with. The cut takes away the ceilings, the upper walls and the arches over the doorways, more than 3 yalms over the floor. The rings, the railings and most of the pointed ornaments stay.",{"box":[176,118,337,393]}),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in L],open("out/handoff.json","w"),indent=1)
