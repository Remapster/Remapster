import json
d={"format":"remapster-review-delta/1",
"summary":"The ways are complete, joined and open at the three passages, and their walls follow the foot of the banks in the data. The hills between them are left out as unreachable; the reason given for that does not hold in the height map, so the game has to settle it. The trees on the hills are thinner than on the game map.",
"remarks":{},
"coverage":{
"I-7":"wood on the hill north of the way, clear of the wall; no way here; clean",
"G-8":"the passage at (924,1044) is open and fades out; walls join; the hill is bare paper",
"H-8":"hollow trunk way, passage at (988,980) and the way at door _pee are open: doors calls _pee a wall through, but both lines run beside the way; grassy slope at (1072,1043) is behind the wall, see the finding on the hills",
"I-8":"the passage at (1180,980) is open; walls follow the data; the hill south of the way has one tree, see the finding on the trees",
"G-9":"wall follows the foot of the bank; the slope at (908,1158) goes up behind it, see the finding on the hills",
"H-9":"ways join and are clear; ledge-1 stands on a real drop of 1 to 2.5 yalm and may end open at (1034,1185), where lint flags it, as the shelf meets the floor east of it",
"I-9":"way round the east bend is clear; the bumps at (1094,1112) and (1158,1115) are solid trunks; wood clear of the walls"},
"new":[
{"role":"data","cell":"H-8/d3","box":[860,944,1184,1208],"ids":[],"severity":"medium","category":"missing",
"title":"Can players climb to the hilltops? The reason for leaving them out does not hold",
"text":"The hilltops, about 8 yalms up, are bare paper because hills-not-floor says no slope under 45 degrees leads up to them. Measured on the height map (slope over about 1.25 yalms, small spots smoothed), narrow slopes of at most 45 degrees do lead up. The clearest: from (1065,1038) over (1073,1045) and (1078,1051) to (1084,1057), at most about 41 degrees, a strip of grass in the 3D view; and from (909,1150) over (908,1158) and (904,1162) to (898,1159), at most about 43 degrees. At their narrowest they are about 1.2 and 0.6 yalm wide. The brief also counts the hilltops as floor players reach. Against it: the game map draws trees there, and the thickets that close the ways would be useless if people could walk round them over the hills. So the map may well be right. Please try the two slopes in the game. If nobody gets up, the map stays as it is; if people do, the hilltops are floor and the surveyor has to take them back in. Also in: G-8, G-9, H-9, I-8, I-9."},
{"role":"decorator","cell":"I-8/b2","box":[1088,1000,1168,1034],"ids":["wood.weald"],"severity":"low","category":"design",
"title":"The hills between the ways have too few trees",
"text":"The game map fills the hills between the ways with trees as dense as the wood outside. Here the hill in the box has one tree at (1101,1017) and is bare from about x 1115 to 1160, and the south-west part of the middle hill, round (1055,1125), has none. Where a tree fits between the walls without touching them, one or two single trees there would show that these are wooded hills. The ways stay clear. Also in: H-9."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 264/7, Yorcia Weald [U]

The ways, their walls and the three open passages agree with the data. Two findings: one for the editors (`data`, medium), one for the decorator (low). Nothing sends the map back.

## What I am unsure of

- **The hilltops.** The surveyor left them out because no slope under 45 degrees leads up. My own measurement on the height map finds narrow ones, the clearest at (1065,1038) to (1084,1057) and at (909,1150) to (898,1159). They are only about 1.2 and 0.6 yalm wide at their narrowest, and the method smooths small spots, so this is no proof that a player gets up. The game map (trees there) and the thickets that close the ways speak for leaving the hills out. Only a try in the game settles it.
- **The game map** is faint and may sit off the data, so I compared the trees by area, not one by one.
""")
