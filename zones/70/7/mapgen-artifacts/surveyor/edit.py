import json
p='out/trim.json'; d=json.load(open(p))
back=["sal_back3_m","sal_back4_m","sal_back5_m"]
t,s=d['trims']
t['ops']=[t['ops'][0],
 {"op":"keep","names":["wt_bld01a","wt_bld02","wt_bld03"],"why":"the closed building the game map fills with gold: its roof and towers show its outline"},
 {"op":"drop","names":back,"why":"backdrop mountains in the east, 25 to 80 yalm up; the game map does not draw them"},
 {"op":"notfloor","names":back,"why":"hilltops nobody can reach: the backdrop mountains"},
 {"op":"notfloor","box":[182,292,258,311],"h":[6,36],"why":"roofs, awnings and window sills of the closed building opposite the grandstand"},
 {"op":"notfloor","box":[183.5,296.8,256.5,305.4],"h":[-1,1],"why":"ground sheet inside that closed building, behind shut doors"},
 {"op":"notfloor","box":[182,328,258,349],"h":[-1,1],"why":"ground sheet inside the solid base of the grandstand, closed by its walls"},
 {"op":"notfloor","box":[182,326,258,368],"h":[15.6,36],"why":"wall tops, door roofs and canopies of the grandstand"},
 {"op":"notfloor","names":["_sal_w02_h"],"why":"tree tops"}]
s['ops']=[s['ops'][0],{"op":"drop","names":back,"why":"backdrop mountains in the east; the game map does not draw them"}]
s['tracing']={"tracers":"city-wall-tracer"}
json.dump(d,open(p,'w'),indent=1)
