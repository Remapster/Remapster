import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The stairs up to the third floor are open at their foot again: the south-east quarter is plain floor, reached from the east corridor and from under the flight, and a line ends the flight above it. The name Second Floor and the tower's outline are as on the zone's other maps. Only a blemish at the end of the stair's rim is left."
d['coverage'].update({"F-11":"tower outline recoloured, foot of the south-west room unchanged","G-11":"foot of the south-west room, unchanged"})
d['new']=[{"role":"compose","cell":"J-10/a1","box":[1230,1212,1240,1226],"ids":["ledge-t43ae3"],"severity":"low","category":"design",
"title":"The free end of the stair's rim is cut off square",
"text":"The inner rim of the stairs up ends in the open at (1235,1221), beside the foot of the stairs, and is drawn there at full width with a square end. W-10 asks for a taper at an end in the open, as compose gives the free ends of ledge-1 and ledge-2 at the stairs down. No other wall line is within 6 px of this end. Right would be a point, like those two. The cartographer's line itself is right: the data has the rim there, over 1 yalm high."}]
d['changes']=[
{"id":"F004","status":"fixed","why":"The south-east quarter is plain main floor, open to the east corridor and to the foot of the stairs, and its stair lines are gone. I agree with both points of the reply. No dashes: the walls below run within about 6 px of the flight's own edge, and between them the room is open. The line at x=1216 is right too: it is the edge of the flight's end, 12 yalms over the floor (W-05), it belongs to the upper level as ledge-3 does and closes no way, and without it F001 would come back."},
{"id":"F005","status":"fixed","why":"The outline is rm-s-decoration with data-unreached, as the finding asks, and is drawn pale with its shape unchanged."},
{"id":"F006","status":"fixed","why":"Second Floor stands centred at (1024,416) as a place label, clear of the grid lines and 47 px from the outline."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
