import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="W-08 is met: the two rocks that stand free in the south hall have a closed outline with bare paper inside, and the wall runs round the rock at the three ramp mouths as ramp-rock-shoulders asks. All ways and both passages are open. One finding: at two more corners, G-8 and F-9, the wall still cuts behind a block of rock that the game map goes round."
d['remarks']={"cartographer:ramp-rock-shoulders":"followed: the wall has the points of the remark at H-6, H-7 and I-7, the floor's edge goes with it, all three ramps stay open and the low shelves have no line"}
d['changes']=[]
d['new']=[{"role":"cartographer","cell":"G-8/d3","box":[938,1040,964,1072],"ids":["wall-t31ef8","wall-tca1a0","floor-1"],"severity":"medium","category":"correctness",
"title":"The wall cuts behind the rock at two corners, G-8 and F-9",
"text":"At two corners the wall runs behind a block of rock, which so counts as floor. It is the same fault as in ramp-rock-shoulders, at two places that remark does not name. The rock sticks out about 15 px from the drawn wall and its top is about 2.4 yalm over the floor, with a steep face (heights -19.4 to -17.1 at x 940 to 944, y 1048; -19.4 to -17.1 at x 812 to 818, y 1126). The game map runs its wall round it at both places, so it is no low shelf of W-05. Right would be, along the foot of the rock: G-8, wall-t31ef8, from the wall at about (951,1063) over (944,1053), (941,1049), (941,1044), (947,1043), (953,1049) and (960,1056) back to the wall at about (963,1059). F-9, wall-tca1a0, from the wall at about (823,1113) over (818,1121), (813,1126), (813,1132), (820,1132), (827,1126) and (832,1120) back to the wall at about (835,1116). The floor's edge follows the new line. The low shelves that run on from both rocks along the wall get no line. Also in: F-9."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 174/16 (Kuftal Tunnel)

One finding, medium, for the cartographer: at two corners (G-8 at about (948, 1048) and F-9 at about (820, 1126)) the wall cuts behind a block of rock that the game map goes round.

The ticket's rule W-08 is met: the rocks at (1025, 1035) and (1216, 1013) have a closed outline with bare paper inside. The remark ramp-rock-shoulders is followed at H-6, H-7 and I-7. All 22 cells were looked at. Lint, reach, doors, labels, leaders and decor-check report nothing; the drops check lists 10 drops of up to 1.8 yalm, all low shelves or steps beside a wall.

## Routes

- West passage to 174/2 to the west chamber: F-7, E-7, E-8, F-8. Open, no doubt.
- West chamber, north end to south end: F-7, F-8, F-9, F-10. Closed at both ends; the slots there lead nowhere.
- West chamber to the south hall: F-9, G-9, G-8, H-8. Open; the two corners of the finding lie on this way, which stays wide.
- South hall to the north hall by the north-west: G-8, G-7, G-6, H-6. Open; the rock at the ramp mouth reads as wall.
- South hall to the north hall by the south ramp: H-8, H-7, I-7. Open.
- South hall to the north hall by the east: J-8, J-7, I-7. Open; the free rock at I-8 and J-8 can be passed on both sides.
- North hall to the pit: I-6. A dead end that the brown pit explains.
- South hall to the east passage to 174/2: I-8, I-9, J-9, K-9. Open, fades out.

## Unsure

- **The two free rocks (H-8, I-8).** They are 3.5 to 4 yalm high, but one side of each is less steep and the data counts them as floor, so somebody may be able to get onto them. I judge them too high to be the low mounds of W-08, so the outline is right. Only a try in the game can settle it.
- **The two smaller rocks (I-8), at (1107, 1033) and (1133, 1014).** They are 12 to 14 px wide and about 2 yalm high. On the south-west side the heights rise without a step over 1 yalm, so I agree with the cartographer that they are low mounds without an outline. It is a close call.
- **The pit (I-6).** The data does not say whether players can drop in and come out elsewhere. If they can, it is a hole (W-11) and no pit (W-12).
""")
