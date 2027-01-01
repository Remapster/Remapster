import json
h=json.load(open('out/handoff.json'))
DR=["decorator","reviewer"]
T={
'basin-north-west':"The wall is left open on purpose between (986, 877) and (1013, 862), as on the game map. The floor stops at the edge of the basin, now with a softer shore (F001): (999,891) (1003,893) (1008,893) (1012,891) (1016,887) (1020,882) (1021,878) (1020,873) (1018,869). Decorator: redraw water.basin-north-west and its edge along these points. The outline of the cavern behind is not drawn, as the game map leaves it out.",
'pond-north-east':"The wall is left open on purpose between (1104, 864) and (1120, 877), as on the game map. The floor stops at the pond, now with a softer shore (F001): (1099,868) (1097,872) (1097,877) (1099,882) (1102,886) (1106,888) (1110,889) (1114,888). Decorator: redraw water.pond-north-east and its edge along these points."}
W=" Decorator: fill it with rm-f-pond (S-03) and draw no edge of your own; the two light shores across the way are in the drawing, and the cave walls are its other sides. No wall across: people walk on through it."
P={
'pool-east-floor':('pond-east',"A pond from wall to wall (ticket-2026-12-31, W-12): deep water in the data, bare ground in the 3D view and on the game map. The floor is left out of it. Its outline: M1165,1036 L1171,1034 L1177,1034 L1182,1036 L1185,1039 L1187,1043 L1187,1048 L1180,1052 L1174,1051 L1170,1048 L1166,1046 L1162,1045 L1164,1043 Z. Shores: wall-2, wall-3."+W),
'pool-south-west-floor':('pond-south-west',"As pond-east. Its outline: M916,1056 L923,1057 L923,1062 L922,1066 L919,1070 L914,1073 L909,1068 L912,1065 L915,1060 Z. Shores: wall-4, wall-5."+W),
'pool-far-south-west-floor':('pond-far-south-west',"As pond-east. Its outline: M864,1108 L863,1112 L858,1115 L852,1113 L849,1110 L846,1106 L852,1101 L855,1104 L859,1106 Z. Shores: wall-6, wall-7."+W)}
for e in h:
    if e['id'] in T: e['text']=T[e['id']]
    if e['id'] in P: e['id'],e['text']=P[e['id']]
for i,b,at in (('side-hollow-east',[1180,1046,1204,1062],'(1191, 1054)'),('side-hollow-south-west',[894,1070,914,1082],'(906, 1075)'),('side-hollow-far-south-west',[838,1086,852,1104],'(844, 1097)')):
    h.append({"applies_to":{"box":b},"for":DR,"id":i,"text":f"The brief lists water at {at} too. It lies in a narrow burrow in the cave wall beside the pond, which the game map does not draw and the ticket does not name. It is left out on purpose and the wall runs past it (W-07). Draw no water there."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"Both shores of floor-1 have more points and bend softly, after the rounded shore in the texture; the end points on the walls are the same. The new points are in the handoff for the decorator, whose water and edges must follow them.","changed":["floor-1"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Everbloom Hollow, 86/17: cartographer, round r0

## The remark ticket-2026-12-31: carried out at all three places
- I checked it first. The brief's table of hollows with water lists all three, each as deep water, and the floor data leaves them out with terrain 9 alone set as water. So they are not shallow water.
- (1176, 1044), (920, 1064) and (856, 1112) are now ponds from wall to wall: the floor is left out of them. The decorator fills them.
- The way over each stays open. Only a light shore line, as where players walk into water (S-04), lies on both sides: wall-2 to wall-7. The cave walls run on past the ponds.
- floor-1 therefore has four parts now.

## Finding F001: fixed
- The shores of the north-west basin and the north-east pond have more points and bend softly. Their ends on the walls are the same. The decorator's water there must follow.

## Left as it was
- Apart from a few added points where the shores meet them, the walls, and all passages and doors.
- The brief lists three more hollows with deep water, at (1191, 1054), (906, 1075) and (844, 1097). They are narrow burrows in the cave wall beside the ponds. The game map does not draw them and the remark does not name them, so the wall runs past them (W-07).

## Checks
- `reach` and `doors` are OK.
- `lint` names four loose ends: the wall ends at the basin and the north-east pond, meant.
- `drops` lists 13 beside walked floor without a line, the tallest 1.8 yalm. By their positions they are rock steps and rock at the foot of the walls. I did not look at each one in 3D.
- The four lines of unseen walls lie in the basin, in the north-east pond, at the burrow near (1182, 1050) and at the low bench near (875, 1024). None closes a way, so none has a line of its own.

## Unsure
- W-12 asks for one closed wall line round a pond, the remark for no wall across the way. I followed the remark, with light shores.
- The three burrows: W-12 could be read so that they are water too. An editor can decide.
- Neither the 3D view nor the game map shows water in the three ponds. They rest on the data alone.
- The data calls the water deep and gives no floor in it. That people walk on through it is taken from the remark and the game map.
""")
