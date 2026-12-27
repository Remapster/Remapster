import json
def cell(b):
    x=(b[0]+b[2])/2;y=(b[1]+b[3])/2
    return chr(65+int((x-64)//128))+'-'+str(int((y-64)//128)+1)
N=[]
def f(m,role,sev,cat,box,ids,title,text):
    N.append(dict(map=f'205/{m}',role=role,cell=cell(box),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
f(1,'cartographer','medium','design',[860,735,1440,1320],['ledge-tecff4','ledge-t957ca','ledge-1','ledge-2','ledge-3','ledge-4','ledge-5','ledge-6'],
 'The nine sunken pits are not drawn as pits, as on maps 3, 5 and 17',
 'The nine hollows of the game map are steep-sided pits, about 3 to 4 yalms deep, with no way on at the bottom (height map: floor -0.1, bottom -3.7 at (1018,910); mg view shows the same pit as on maps 3 and 5). Maps 3, 5 and 17 draw them as pits (W-12), closed and brown. Here they have a ledge on part of the edge only, or none at (903,755), and the floor runs on under a tan patch. Right: one closed wall line with data-pit="1" round each, where the ground drops, and its floor taken out. Keep the way past each one open. At: (903,755), (1175,763), (893,908), (1019,910), (1022,1293), (1265,1013), (1137,1143), (1295,1158), (1412,1010). Also in: G-6, I-6, G-7, H-7, H-10, J-8, I-9, J-9, K-8.')
f(1,'decorator','medium','design',[860,735,1440,1320],['lava-g6','lava-i6','lava-g7','lava-h7','lava-h10','lava-j8','lava-i9','lava-j9','lava-k8'],
 'Tan patches stand in for the pits',
 'These nine patches are the decorator\'s fill for pits that maps 3, 5 and 17 show in the brown of a pit, and map 4 in gold: one kind of thing in three styles (Z-01). compose fills a pit by itself (W-12). Right: take these nine patches out once the cartographer has marked the pits, so that only the pit fill shows. Also in: G-6, I-6, G-7, H-7, H-10, J-8, I-9, J-9, K-8.')
f(4,'cartographer','medium','design',[874,1188,1430,1243],[],
 'The two pits in the tunnel corners are not drawn as pits',
 'At (895,1225) and (1408,1205) the ground drops from about 0 to -3.7 yalms with steep sides and no way on, the same pits as on maps 3, 5 and 17, which draw them as pits (W-12). Here the floor runs on under a gold shape. Right: one closed wall line with data-pit="1" round each, and its floor taken out. The way round the corner stays open. Also in: G-10, K-9.')
f(4,'decorator','medium','wrong',[874,1188,1430,1243],['hollow-southwest','hollow-southwest-edge','hollow-east','hollow-east-edge'],
 'Two pits are filled with gold like buildings',
 'Gold is the fill of a building here, and these are pits about 3.7 yalms deep. Maps 3, 5 and 17 show the same pits in the brown of a pit, so a player coming from map 2 or 16 reads two different things (Z-01, W-12). Right: take these four shapes out once the cartographer has marked the pits; compose fills them. Also in: G-10, K-9.')
f(2,'cartographer','medium','missing',[755,864,928,1303],['ledge-t38a64','ledge-tfbbfe'],
 'Two pits have an outline but no fill',
 'At (772,883) and (909,1284) the ground drops from about 0 to -4.1 yalms (height map; mg view shows steep sides all round). The outlines have no mark, so the pits look like raised rocks on flat floor. The same kind of pit on map 16, at (1275,1165), and on maps 3, 5 and 17 is filled. No floor leads on at the bottom, so it is a pit (W-12). Right: data-pit="1" on both closed lines, and the floor taken out inside. Also in: F-7, G-10.')
f(2,'cartographer','low','design',[618,912,662,962],['floor-13'],
 'The passage to map 16 is dashed, every other passage is solid',
 'The sides of the way past the edge at (640,940) are dashed. Map 16 draws the same way with solid sides, and so do both maps at each of the other passages, though all are tunnels in rock. No other way of this map lies over it. Right: data-covered="no" on this floor (E-02), so that the sides go on solid.')
f(16,'cartographer','medium','wrong',[976,974,1070,1070],['ledge-tb6741'],
 'The lava in the crater is drawn as a hole here, as gold on maps 2 and 18',
 'The middle of the crater is one landmark on three maps. All three game maps draw it as the same gold shape, and maps 2 and 18 follow it. Here it has data-hole and the brown of a hole, as if people could drop through to another map. In the texture and in mg view it is the glowing lava at the bottom of the crater, and no other map lies below it. Right: take this hole line out and let the crater floor run on under it; the decorator draws the lava (Z-01, L-01).')
f(16,'decorator','medium','missing',[976,974,1070,1070],[],
 'The gold lava in the middle of the crater is missing',
 'Maps 2 (shaft-glow) and 18 (lava-pool) draw the lava in the middle of the crater in gold, as their game maps do. The game map of this one has the same gold shape at (1026,1024), and the finished map has none. Right: the same landmark here, one gold shape with a thin outline, once the cartographer has taken the hole out (Z-01, L-01). The three red arrows stay clear of it.')
f(16,'cartographer','low','design',[1135,466,1390,1290],['ledge-t0eec2','ledge-t901f7','ledge-905','ledge-t4ee0b','ledge-tc9056'],
 'Five small pits are marked as holes',
 'These five are closed pockets about 4 yalms deep with no floor that leads on and no map below, the same as the pits of maps 3, 5 and 17, but they have the lighter fill of a hole. Right: data-pit="1" in place of data-hole (W-12). The two large ones at (672,1283) and (737,1278) stay holes: people walk on from their bottom into the side caves. Also in: J-4, K-4, J-9, I-10.')
f(15,'cartographer','medium','design',[975,922,1202,997],['wall-t2931d','wall-t2931d.1'],
 'The side caves of the twin holes are drawn otherwise than on map 16',
 'The caves west and east of the two holes are floor at about -24 yalms, reached by dropping in. Map 16 has the same place at (700,1280), and draws it with floor, solid walls beside the upper room, and dashes only under the rock bridge. Here the caves have thin brown dashes and no floor, so they read as a covered way or as nothing. Right, as on map 16 and F-07: their floor, on the lower level, with solid walls beside the room, and between the two holes the walls under the bridge in walls-hidden (Z-01, F-02). Also in: H-7, I-7.')
L=('The chamber floor lies at -4 yalms and a shelf runs round it at about 0. Between them the ground drops by 3 to 4 yalms within 1 to 2 yalms, more than people can climb. Map 5 has the same kind of chamber and draws this ledge inside its wall (its ledge-1 to ledge-12); here the shelf and the chamber are one flat floor without a line (W-05, Z-01). ')
f(3,'cartographer','medium','missing',[690,694,1230,1360],[],
 'The ledges round the two chambers are missing, map 5 has them',
 L+'You can see it at (972,760): 0.1 at x 963, -4.0 at x 975; and at (1204,890). Right: ledge lines at the drop as on map 5, where the shelf is wide enough to show, and open where a tunnel slopes down into the chamber. Also in: F-9, F-10, G-9, H-6, I-6, I-7.')
f(4,'cartographer','medium','missing',[770,825,1300,1225],[],
 'The ledges round the three chambers are missing, map 5 has them',
 L+'You can see it at (780,900): -0.3 at x 776, -4.0 at x 782. Right: ledge lines at the drop as on map 5, where the shelf is wide enough to show, and open where a tunnel slopes down into the chamber. Also in: F-7, F-8, G-7, I-7, J-7, H-9, I-9, J-9.')
f(5,'decorator','low','design',[998,806,1012,850],['flame-crack'],
 'A crack in the floor that the other maps leave out',
 'The narrow groove across the tunnel is also on map 1, at (1067,763), in the same shape, and is not drawn there. The game map shows it on neither. The dark stroke across the way looks like a barrier. Right: take it out, so that the two tunnels look alike (Z-01).')
f(5,'cartographer','low','missing',[1097,812,1118,842],[],
 'The pit in the north-east corner is not drawn',
 'At (1108,828) the ground drops from about 0 to -3.0 yalms over some 6 yalms, in the corner of the tunnel. Map 1 has the same corner pit at (1175,763) and shows it. The game map leaves this one out. Right: a closed wall line with data-pit="1", as at (1088,967) on this map (W-12).')
json.dump({'format':'remapster-review-delta/1','summary':'All 16 passages line up and are open on both maps, and the exit names agree. The maps differ in how they draw the same things: the small pits have four styles, the lava of the crater is gold on two maps and a brown hole on the third, the side caves of the twin holes differ between maps 15 and 16, and only map 5 has the ledges round its chambers.','new':N,'changes':[]},open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
for n in N: print(n['map'],n['role'],n['severity'],n['cell'],n['title'])
