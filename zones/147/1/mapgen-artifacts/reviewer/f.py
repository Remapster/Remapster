import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is close to the game map and reads well: faces, mud ways, bridges, all 16 burrows, exit and label are in place. One islet that people walk up to by a ramp is drawn as closed, and the four covered ways down to map 147/15 end square with a stray pale strip behind them instead of fading out. The rest are blemishes in the mud fill."
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['new']=[
f('cartographer','F-9/d2',[810,1129,835,1152],['wall-46'],'medium','wrong','wall-46 closes the islet that a ramp leads up to',
 "The handoff islet-north calls it a short plank left undrawn, and the islet is marked as meant to be cut off. It is a ramp: along (812,1131) to (822,1141) the surface height rises evenly from -1.0 to 1.2 yalm with no step over 1 yalm, and mg view at 808,1127 yaw 135 shows a broad ramp with side beams lying from the mud to the grass. So wall-46 crosses a way people walk (W-04). Right: the ring is open where the ramp meets it on the north-west side, and the ramp, about 5 px wide from (815,1134) to (819,1138), is plain floor with its two side edges. Take the meant entry for this islet out; reach should then find it joined. The decorator's mud fill has to leave the ramp free afterwards. islet-west has no ramp and stays closed."),
f('cartographer','F-8/c1',[723,946,787,1009],['floor-33','floor-34','floor-35','floor-36'],'medium','design','The covered ways to map 147/15 end square, with a pale strip behind',
 "Past the end of each covered way the piece on context shows as a faint straight-edged strip on the plateau: rm-f-floor_field on top of the same field floor, without sides and without a fade. The paper-coloured way itself stops with a square cut and its dashes stop with it. E-02, E-03: the way runs on a little past the edge of the map between its dashed sides and fades out to nothing. A covered way has the paper colour (E-08), so these four pieces want rm-f-paper like floor-29 to floor-32, not field. floor-35 also runs on to (1339,815), into the bank wall-15 of the next mud way: end it before that bank, or let it follow the bend of the way. If the sides or the fade still do not come with the right class, say so in a handoff, as that part is compose's. Also in: H-7/c2 (floor-34), J-6/d3 (floor-35), K-8/c2 (floor-36)."),
f('cartographer','F-10/b1',[718,1132,881,1352],['wall-t7a1a8','wall-t8546e','wall-t5a0d9','wall-t91e13','wall-tfc6cc','wall-ted4c3','wall-t05f25'],'low','missing','Small islets with steep sides have no line',
 "The mud has more islets like the two that are drawn (wall-46, wall-49), about 5 to 6 yalm across and 1.5 to 1.7 yalm high, so nobody walks up them: at (752,1234), (826,1242), (811,1218), the pair at (840,1170) and (854,1174), (724,1346) and (1271,758). They are over 9 square yalms and the drop is over 1 yalm, so they have a line (W-05). The game map leaves them out, as it does the two that are drawn. The flat reed patches, such as at (874,1143) and (760,1193), rise less than 1 yalm and stay out. Also in: F-9, G-9, J-6, E-11, F-11."),
f('decorator','E-10/c2',[640,1224,700,1290],['mud.south','mud.north-west','mud.east'],'low','design','The mud fill leaves pale slivers along the banks',
 "The fill is a coarse outline of its own, up to about 3 px off the drawn bank at the bends and about 1 px off along every bridge, so a pale line runs between green and wall; elsewhere it lies over the wall. S-01: a fill may run under its shore line. Right: the edge follows the bank's own points, on the wall line, and along bridges on the bridge's edge line, so that the wall hides it. Clearest at (672,1240), (876,1124), (1442,950), (735,983). Also in: F-7, G-6, H-6, I-7, J-8, K-7, F-9, G-9, F-10, H-10."),
f('compose','E-7/a2',[572,845,618,880],['mud.north-west'],'low','design','The mud fill does not fade at the west exit',
 "Ground and banks fade out toward x 574, but the green keeps full strength to a straight edge at x 575 (E-02: all of it fades out). A fill on decorations gets no fade; handoff mud-end-west says the same. The game map ends it straight too, so it is only a blemish. A faint upright seam in the tone also shows across mud and ground at x 614, where the context pieces begin."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of 147/1

Two medium findings, two low ones for the roles, one low one for compose.

Unsure of:

- **The ramp to the north islet.** Height map and 3D view show a ramp with no step over 1 yalm. The walkable data gives the islet as a piece of its own, and the marker `mute` lies near it. I did not see it walked in the game.
- **The covered ways' ends.** The class of the four context pieces is the cartographer's; whether the missing sides and fade follow from it or are compose's, I could not test.
- **The small islets.** The rule asks for a line, the game map draws none. I raised it as low.
- **Three landing stages at the banks**, at (736,1132), (861,1220) and (766,1246). They rise in steps of about 1.5 yalm, more than the climb of 1 yalm, so I agree with the closed bank there.
- **The furnace huts** are not on the game map. I left them: they explain why people walk round them.
- **The mud's green** is the pond colour, though mud is walked on. It is what the game map shows, and I accept it.
- **Drops** lists 110 places. I looked at them by kind and by picture, not one by one: huts, rocks, islets and stair mouths.
""")
