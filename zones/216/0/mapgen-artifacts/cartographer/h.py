import json
D=["decorator","reviewer"]
def e(i,t,b,f=D): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
L=[
e("cove-l7","Places 1 and 14: the way to Lufaise Meadows is now a dead-end cove, closed by rock all round, as on the game map. No exit name or arrow here. The game map draws its east tip about 6 px further east; the wall follows the data.",[1385,815,1485,880]),
e("conflux-1","The marker verdical_conflux_1 at (1440, 874) was placed by hand and falls about 4 px south of the cove's wall, on the bank (22.7 yalm; the cove floor is about 16). The brief asks for floor under it. The wall follows the rock, so the marker's position needs a check; (1440, 864) is on the cove floor.",[1430,860,1450,884]),
e("maw-cove","The marker maw_abyssea_left at (1468, 827) is on the floor, but only 2 px inside the cove's north wall, so its icon will cover the wall.",[1456,818,1480,840]),
e("closed-h4","Places 8 and 13: the exit is gone. Floor ends 6 px into the old tunnel mouth, with a wall across, where the data's floor ends. No name or arrow.",[936,484,1012,510]),
e("closed-g7","Place 3: the tunnel behind the mouth is gone, so the covered way is out and a wall closes the mouth.",[816,880,860,920]),
e("closed-k8","Places 4 and 15: exit and tunnel gone, wall across the mouth. No name or arrow.",[1380,1040,1436,1102]),
e("closed-k10","Places 5 and 16: exit and tunnel gone, wall across the mouth. No name or arrow.",[1412,1234,1468,1294]),
e("hut-e7","Place 6: the hut is gone in the game, so its room is out. Plain ground.",[668,924,696,960]),
e("hut-j11","Place 7: the hut is gone in the game, so its room is out. Plain ground.",[1260,1338,1296,1368]),
e("beach-l12","Place 2: miharidai (by its name a lookout) and two pieces of ground are gone, but the shore's shape is as drawn, so walls and floor stay. Take out any landmark for the lookout.",[1456,1468,1540,1512]),
e("small-things-i11","Place 10: only a small hut or camp object and a fence are gone, which this drawing never had. Take out any decoration for them.",[1168,1336,1192,1360]),
e("sairo-h9","Place 9: sairo is gone; new ground is level with the floor round it, so nothing changes in walls or floor.",[1000,1160,1020,1180]),
e("sairo-g9","Place 11: sairo is gone. Low remains of a frame stand at about (920 to 939, 1078 to 1091), too small to draw. Nothing changes in walls or floor.",[916,1074,942,1096]),
e("sairo-h8","Place 12: sairo and a small object are gone; nothing changes in walls or floor.",[1012,1048,1032,1064]),
]
json.dump(L,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 216/0 Abyssea - Misareaux, r0

No remarks and no findings this round. The drawing began as the one of 25/0; only the places in the brief's table changed.

## Changed
- **L-7, K-7 (1, 14)**: the way out is a dead-end cove now. Its floor is the map's floor, with one natural wall round it along the foot of the rock.
- **H-4, K-8, K-10 (8, 13; 4, 15; 5, 16)**: exits gone. Covered ways and the floor beyond are out. The floor goes on 3 to 9 px into each old tunnel mouth, as far as the data has floor, and a wall closes it.
- **G-7 (3)**: tunnel gone, closed in the same way.
- **E-7, J-11 (6, 7)**: huts gone, rooms out.

## Left as it was
- **L-12 (2)**, **I-11 (10)**, **H-9, G-9, H-8 (9, 11, 12)**: what is gone was not in the drawing, and the ground's edges are the same.
- The other covered ways, the two lookouts and the ravine at J-9: not in the table.

## Unsure of
- The four closed mouths have plain walls, not the dashed lines of a covered way (E-01). What is left is a mouth of up to 9 px at the end of an open way, too short for dashes to read, and dashes would look like a way on.
- At H-4 and K-10 the game map does not show the last px of the mouth; the data does.
- The marker verdical_conflux_1 (1440, 874) lies about 4 px outside the cove's wall, on the bank. It was placed by hand; I kept the wall on the rock.

## Checks
lint, reach and doors: nothing the original does not have too. Drops: 1531 without a line beside walked floor are listed as not in the original. I did not go through them one by one, as the land outside the table's places is approved.
""")
