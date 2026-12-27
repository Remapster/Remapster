import json,sys
C=[([140,265,177,308],14,"cave ceiling (22 to 24) over the southwest cave, floor 9 to 10"),
([177,274,200,295],13,"tunnel ceiling over the way to the southwest cave, floor 8 to 11"),
([187,270,200,274],7,"ceiling over the lower part of that ramp, floor 2 to 5"),
([233,226,247,238],12.5,"ceiling over the crest between the middle and the north cave, floor 6 to 10"),
([233,221,247,226],7,"ceiling over the north ramp of that crest"),
([233,238,247,243],7,"ceiling over the south ramp of that crest"),
([265,217,286,238],13,"ceiling over the crest between the east middle and the northeast cave, floor 6 to 11"),
([286,217,291,230],7,"ceiling over the east ramp of that crest"),
([266,238,280,243],7,"ceiling over the south ramp of that crest"),
([236,314.5,243,325],6.2,"ceiling over the foot of the way south, floor 2 to 4"),
([243,314.5,245.5,325],9.5,"ceiling over the climb of the way south, floor 6"),
([245.5,314.5,260,330],13,"ceiling over the way to map 212/1, floor 10"),
([314,250,322,264],-6,"a wall spike of the east cave"),
([314,264,322,282],1,"ceiling over the ramp down to the east cave, floor -2 to -8"),
([322,232,382,282],-6,"ceiling (3 to 4) over the low east cave, floor -10"),
([344,215,382,232],-6,"ceiling over the north end of the low east cave, floor -10")]
ops=[{"op":"cut","h":4,"why":"cave ceiling (5 and more) over the caves and tunnels with their floor at -1 to 0"}] if len(sys.argv)<2 else json.loads(sys.argv[1])
ops+=[{"op":"cut","h":h,"box":b,"why":w} for b,h,w in C]
json.dump({"format":"remapster-trim/2","trims":[{"name":"tunnel","why":"all caves and the tunnels between them; no floor lies over another","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)
