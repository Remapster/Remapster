import json
p = "out/review-delta.json"
d = json.load(open(p))
d["summary"] = ("The map is close to done: every way, exit and passage is open and the walls follow the data and the game map. "
                "Two faults of the cartographer's remain, both rock drawn as floor along a wall: the doorway in the passage to 174/15 is far too wide, and three shoulders of rock are missing from the wall line.")
d["new"] = [
 {"role": "cartographer", "cell": "G-9/c3", "box": [864, 1144, 926, 1190], "ids": ["wall-t44f28", "wall-te38a1", "floor-1"],
  "severity": "medium", "category": "correctness",
  "title": "The doorway of _4u0 is drawn as wide as the whole passage",
  "text": "At door _4u0 the map shows an open way about 45 px wide, from wall-t44f28 at x 869 to the corner of wall-te38a1 at (919, 1185). In the data it is a narrow doorway between rocks. "
          "The large rock on the west, (872, 1147) to (896, 1173), is not free-standing like the boulders on the sand: it is joined to the west wall. From the wall to x 892 the height map is at 13 to 15 yalm between y 1152 and 1168, and the floor beside it at 10.5. "
          "On the east a rock at 12 to 13 yalm runs from (911, 1173) to the wall corner near (920, 1186). R-06 (dungeon) wants a doorway at its true width, and W-05 a line at a drop people cannot walk up. "
          "This goes against the handoffs boulder-door and middle-passage, which keep the passage as wide as its walls. "
          "Right: wall-t44f28 leaves its line near (868, 1146), goes round the rock by about (884, 1147), (894, 1158), (896, 1167) and (888, 1173), and comes back to its line near (871, 1177); the corner of wall-te38a1 reaches out to about (911, 1174). The floor's edge follows both. "
          "Leave the gap between them open, about as wide as the door, with no line across. The small rock in the gap at (903, 1170) stands where the brief has the door: do not draw it. South of the doorway the passage keeps its full width."},
 {"role": "cartographer", "cell": "I-5/b3", "box": [1114, 648, 1142, 678], "ids": ["wall-t22ee6", "wall-t44f28", "wall-t30b1d", "floor-1"],
  "severity": "medium", "category": "correctness",
  "title": "Three shoulders of rock at the wall are drawn as floor",
  "text": "Three steep shoulders of rock stand out 14 to 18 px (4 to 5 yalm) from the wall, and the wall line runs behind them, so the map shows floor where the rock rises some 5 yalm. The walkable floor goes round all three, and the game map has the bend at I-5 and at H-12. W-07 lets a bump go only under 1.5 yalm deep or 2 wide. "
          "The handoff rock-shelves is right that their tops are no bridges, but the rock itself is wall. "
          "Right: take the wall and the floor's edge round each, in a few points. "
          "I-5: wall-t22ee6, from (1123, 650) by about (1131, 656), (1138, 662) and (1132, 672) back to (1118, 675). "
          "G-9: wall-t44f28, from (862, 1118) by about (874, 1117), (882, 1128) and (874, 1135) back to (867, 1142). "
          "H-12: wall-t30b1d, from (1058, 1501) by about (1046, 1502), (1038, 1512) and (1046, 1520) back to (1053, 1526). "
          "Also in: G-9, H-12."},
]
json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
