import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['F-9']="South-west tunnel, its widening and its bend match the texture and heights; no drop across the way. Clean."
d['coverage']['F-10']="The passage to 66/1 runs on and fades out. Clean."
d['summary']="A careful, readable map: both courts, their terraces, corner hollows, ramps, plank bridges, tunnels and all four passages agree with the heights and the game map. One thing is wrong: the pool in the east cave is drawn as a pit."
ev=("The hollow holds water. The data marks 187.5 square yalms of water here, and `mg view 66 3 --at 1190,936 --yaw 0 --pitch -25 --height 2` shows its surface: "
"a dark, see-through sheet whose edge runs level round the rock and the bank, while the ground texture goes on below it. The height map agrees: the bed lies at -3.4 to -5.2 yalms, "
"and the water stops at about -3.4 all the way round. The game map draws a closed shape at this place. W-12 is for a dry shaft; W-11 says that with water in it, it is water. ")
d['new']=[
{"role":"cartographer","cell":"I-7/d3","box":[1173,906,1206,932],"ids":["wall-20"],"severity":"medium","category":"wrong",
 "title":"wall-20 marks the pool in the east cave as a pit",
 "text":ev+"Right: take data-pit off wall-20, so that compose lays no brown fill, and keep the water area out of floor-10 as it is. Keep the wall only along the rock, from 1173,919 by 1186,906 to 1205,931, joined to wall-19 and wall-18. The side towards the floor, 1173,919 to 1205,931 by 1184,929, is the pool's edge, which the decorator draws thin (S-04). Say so in your handoff in place of east-cave-pit."},
{"role":"decorator","cell":"I-7/d3","box":[1173,906,1206,932],"ids":[],"severity":"medium","category":"missing",
 "title":"The pool in the east cave has no water",
 "text":ev+"Right: a pond, rm-f-pond, filling the shape that wall-20 has now, up to the rock on the north and east, with the thin rm-s-water_edge along the side towards the floor. No name. It goes with the finding for the cartographer, who takes off the pit mark and the wall line on that side."}]
json.dump(d,open(p,'w'),indent=1)
