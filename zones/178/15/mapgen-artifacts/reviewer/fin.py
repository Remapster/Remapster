import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The halls, round rooms, alcoves and corridors are simple, closed and true to the data and the game map. One thing misleads: the top of the spiral ramp is walled off, though people walk on there to 178/1. The end of the way to The Celestial Nexus has two small blemishes."
d['coverage']['H-7']="The low way ends open at the zone line, just before the round room's wall. The floor and walls stop there with a seam, and the arrow starts above the wall instead of at the open end: two low findings. The platform is as on the game map."
d['coverage']['H-8']="The low way opens into the spiral room without a line across. The upright part of ledge-tec311 closes the passage to 178/1 at the top of the ramp: a finding. The faint line at the ramp's foot is lighter than a wall and on the game map, so it is fine."
d['new']=[
{"role":"cartographer","cell":"H-8/c3","box":[988,1028,1030,1072],"ids":["ledge-tec311","floor-7"],"severity":"medium","category":"wrong",
"title":"ledge-tec311 closes the passage to 178/1 at the top of the ramp",
"text":"The upright part of ledge-tec311, from (1024, 1031) to (1024, 1069), runs across the whole passage to 178/1, so the ramp ends at a wall and nothing shows that people walk on there. The brief has the passage at (1024, 1051), 11.5 yalms (37 px) wide, at height -36. In the 3D view of the whole zone, from (1040, 1050) looking west, the ramp's floor runs on west at that spot with no edge. The drop to the low floor is there only because this map's data is cut at x 1024. E-01 asks for an open wall at every passage, and E-02 for a short piece of the way past it, at least 32 px where the game map draws none. Right would be: no line across the ramp's top, and a short piece of its floor going on west in context, over the low floor, fading out. It should leave the mouth of the low way at (971 to 984, 1047 to 1067) clear. The round part of ledge-tec311, from (1024, 1069) on, is a true drop and stays. The game map does draw this line, and your handoff passage-178-1 gives the reason for it. If the piece over the low floor reads worse than the line, say so with a picture of it, and the editors can decide."},
{"role":"compose","cell":"H-7/c3","box":[1020,878,1036,914],"ids":["floor-6","wall-te4075"],"severity":"low","category":"design",
"title":"The way to The Celestial Nexus stops with a seam instead of fading",
"text":"At x 1024 the low way's darker tone ends in a hard upright edge, and the piece past it, floor-6, is so pale that it looks like paper. The two walls are cut off square there and do not go on along floor-6. E-02 asks for a floor that goes on without a seam and sides that go on and fade. Only about 10 px are free before the wall of the north round room. Right would be the low tone and both walls fading out over those 10 px, with nothing drawn over the round room."},
{"role":"decorator","cell":"H-7/b2","box":[990,824,1036,882],"ids":["exit.zone_line:z4ye"],"severity":"low","category":"correctness",
"title":"The arrow to The Celestial Nexus starts above the wall, not at the way's open end",
"text":"The arrow's tail is at about (1013, 871), above the upper wall of the low way and west of its open end at x 1024. It looks as if the way out went north through the wall. E-05 has the arrow start where the drawn road ends. Pointing up instead of east is right, as your handoff nexus-arrow says, because the round room lies to the east. Right would be a tail just past the open end, at about (1028, 874), with the arrow going up from there between the wall's end and the round room. An angle of about -80 and a gap of about 22 should do it. The label can stay where it is."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 178/15, The Shrine of Ru'Avitau

All 27 cells are looked at. Three findings: one medium, two low.

## Unsure

- **The line across the passage to 178/1 (medium, cartographer).** E-01 wants every passage open, but the game map draws this line, and the cartographer drew it on purpose. The 3D view of the whole zone shows the ramp's floor going on west without an edge. An open passage would lie over the low floor, which may read worse than the line. If so, it is a question for the editors.
- **The four alcoves as water.** The game map gives them a grey-green of their own and the data flags water, but the 3D view shows only a dark floor. I left them as water.

## Looked at and left

- The two halls with their round rooms have no walked way to the rest of the map. The handoffs say so, and the reach check finds the same.
- The faint line at the foot of the ramp is on the game map and lighter than a wall.
- The drops with no line that the check lists: the largest group is the rims of the two platforms, which their outlines cover. The rest are short bits at the alcoves' edges and at the walls.
""")
