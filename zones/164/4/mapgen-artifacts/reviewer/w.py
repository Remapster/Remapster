import json
d=json.load(open('out/review-delta.json'))
gap="The deck's line stops short of the hall wall and leaves a gap; see the finding on the door decks. "
d['summary']="The map is clear and close to the game map: halls, tunnels, mounds, stages and the way north are where the data has them, and all six doors are open. One fault: at each of the five iron doors the edge beside the deck has no line, so the raised shelf looks like it can be walked up to from the hall."
d['coverage'].update({
"H-6":gap+"The stub and the open door are right.",
"I-6":gap+"The north wall follows the rock.",
"F-8":gap+"The stub and the open door are right.",
"J-7":gap+"The stub and the open door are right.",
"J-8":gap+"The east wall and the stub follow the data.",
"I-7":"The north-east hall's south side and the round hall's top follow the rock and the game map.",
"I-8":"East mound open at its north-west slope and stage open at its steps, both as in the height map; the way in from the west is open.",
"G-8":"Both tunnel mouths are open. The rock at (946, 1054) is under 9 square yalms, so leaving it out is right.",
"H-8":"The narrow spike at (990, 1057) is a real sliver of rock between two tunnels; the ways round it are open.",
"H-9":"The south tunnel and its end chamber follow the texture and the game map.",
"G-7":"Neck at door _4kt is open. West mound open at its north-east slope, which the height map confirms; its lint ends are that slope and the stage's steps. The hollow beside it is walked through and needs no line.",
"H-7":"Middle mound open at its south-west slope, stage open at its steps, both as in the height map. Shacks and crates are left out by F-05."})
d['new']=[{"role":"cartographer","cell":"I-6/c4","box":[1171,801,1188,819],
"ids":["ledge-t6d277","ledge-t0da65","ledge-t586d7","ledge-tca010","ledge-tab763","floor-9","floor-8","floor-7","floor-10","floor-11"],
"severity":"medium","category":"missing","title":"The drop beside each of the five door decks has no line",
"text":"The line of each deck (ledge-t6d277 here) ends at the deck's corner, 3 to 8 px short of the hall wall. Through that gap the hall floor seems to run up to the iron door. In the data a side wing of the same deck fills the gap: planks at about -14.8, on posts, with the ground at -16.3 to -18.1 beside it. The rock shelf behind it also drops about 1.8 yalm within 1 to 2 px, so nobody walks up there; the ladder is the way (W-05). mg view from (1180, 830), yaw 10, shows it. The door-decks handoff says the wing was left out as small, but its edge is the drop. Right would be: the deck's floor and line take in the wing, and the line ends on the hall wall, still open towards the door. Points read from the texture, to check: here (1172, 818), (1177, 813), (1182, 817), wall near (1184, 815). Also in: H-6, ledge-t0da65: (1074, 812), (1069, 807), (1074, 802), wall near (1075, 800). F-8, ledge-t586d7: (812, 974), (807, 979), (803, 974), wall near (800, 975). J-7, ledge-tca010: (1236, 946), (1241, 941), (1246, 945), wall near (1248, 944). J-8, ledge-tab763: (1230, 1044), (1235, 1049), (1230, 1054), wall near (1232, 1056)."}]
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 164/4

One finding, medium, for the cartographer: the drop beside each of the five door decks has no line.

Unsure of:

- The points given for the decks' side wings are read by eye from the texture, to about 1 px.
- The hollow beside each mound: the game map draws a darker patch there, the map nothing. I took the roles' reason, that people walk through it.
- The stubs behind the five iron doors are drawn, though the game map has none and the data lists no way on. They are walkable floor in the data, so I raised nothing.
""")
