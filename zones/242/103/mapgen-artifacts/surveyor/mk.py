import json
t={"format":"remapster-trim/2","trims":[{"name":"tower","why":"the round hall with its bridges, the ramp that winds round it, and the alcove with the beds under its dome",
"target":[{"source":"main"},{"source":"sub","h":[25,28]}],
"ops":[
{"op":"cut","above":3,"why":"the canopy over the middle of the hall and the dome over the alcove with the beds hide the floor under them"},
{"op":"drop","names":["wi_t_bed"],"h":[30.6,37],"box":[277,198,359,277],"why":"the low rim of the dome over the beds, which the cut leaves; the wall and pillars under it stay"},
{"op":"drop","ids":["0:12","0:14","0:15"],"why":"roofs of the ground floor, map 242/102, at 20 to 23 yalms: they stick out north and south-west of the tower and nobody walks there"},
{"op":"notfloor","box":[277,190,372,278],"h":[30.6,37],"why":"top of the dome over the beds: a roof with no way up"},
{"op":"notfloor","ids":["427:12"],"why":"upper edges of the curtains round the beds"},
{"op":"notfloor","box":[240,290,272,322],"h":[46,48],"why":"top of the light over the middle of the hall, 21 yalms up; nothing is drawn there"},
{"op":"notfloor","ids":["0:77","0:155","0:156","0:157"],"h":[28,30.2],"why":"tops of the four stone half domes at the outer ends of the bridges"},
{"op":"notfloor","box":[139,190,374,390],"h":[42.9,45.3],"why":"crest of the outer wall, 45 yalms up; the ramp ends at 41 yalms"}
]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
