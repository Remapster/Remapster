import json
p='out/drawing.svg'; s=open(p).read()
a='M962,1208 L981,1208 L981,1211'; assert s.count(a)==1
open(p,'w').write(s.replace(a,'M962,1211 L962,1208 L981,1208 L981,1211'))
h=json.load(open('out/handoff.json')); by={e['id']:e for e in h}
by['fences']['text']="The straight lines on the South-West Island are rows of iron fences between gravestones, 2 to 3 yalms high (finding F003 and remark yard-fences-missing): a large yard at G-9 and small groups at H-9, H-10 and H-11. wall-91 to wall-106 are the pieces of the remark, short ones too, at the places it measured; leave them all in. Other runs under about 13 px, gravestones and single posts are left out. Loose ends are meant. The game map does not show the fences."
by['fences']['applies_to']['box']=[818,1034,996,1330]
by['fences-way-in']['text']+=" With the pieces of remark yard-fences-missing some ways are narrow, but open: over the fence cross at 872,1086 to the well, between wall-42 and wall-96 near 865,1157, at 919,1138, at 941,1093, and at 945,1316. They keep the measured width of the remark. wall-91 closes the way from 942,1096 to the edge of the island on purpose."
by['fences-way-in']['applies_to']['box']=[828,1068,975,1320]
by['fences-unsure']['text']="wall-91 to wall-106 are tried in the game and block the way (remark yard-fences-missing). The remark does not say whether wall-64 to wall-84, drawn before it, were tried one by one: the texture map and the 3D view show the same fences there, but the height map and the barriers have none. They stay, as the remark asks. The way to the north-west of the island depends on two of them: wall-64 closes the north edge and wall-65 the west edge, so that only the gap near 834,1077 is left."
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report, map 16/0, round r0 of the regeneration for remark yard-fences-missing

**Remark yard-fences-missing: done**
- Pieces 1 to 14 are drawn as built walls, wall-91 to wall-106, at the measured places. Pieces 11 and 13 are two lines each.
- Piece 1 ends at 973,1096, on the line of the island's edge, and not at 974, so that it does not poke out.
- Piece 4 starts on wall-79 at 962,1211, so that it joins piece 10 and the fence there.
- Piece 15 and the two places without a fence: nothing added. No drawn fence was moved or taken out, and no floor changed.

**Remark openings-are-pits: was done, checked again**
- The seven openings have data-pit="1" and their lines are as they were. The way and the round platform in the large one are floor.

**Looked at**
- Every part of the island is still connected. Some ways in the yard are now narrow, about 5 to 7 px from line to line: near 872,1083, 865,1157, 919,1138, 941,1093 and 945,1316. They are open in the preview and keep the measured width.

**Unsure**
- Whether wall-64 to wall-84, drawn before the remark, were each tried in the game. The way to the north-west of the island depends on wall-64 and wall-65.
- Whether people really fit through the narrow ways named above. The pictures show no fence across them.
- About a dozen free-standing ruins of 12 to 13 px on the other islands are not drawn, though wall-33 is as short.
- The game map shows neither fences nor ruins, and could not be lined up exactly with the data. Positions follow the data.
""")
