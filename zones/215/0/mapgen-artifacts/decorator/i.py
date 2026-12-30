from f import *
PATHS={'bay':LineString([(1357.3,1128.9),(1356.5,1129.2),(1355.6,1130),(1354.4,1130.9),(1353.6,1131.6),(1353,1132.5),(1352.5,1133.5),(1352.2,1134.5),(1352.2,1136),(1352.2,1138),(1352.3,1139),(1352.8,1140),(1353.6,1141.1),(1354.7,1141.4),(1355,1142)]),
'up1':LineString([(1374,1098),(1372,1096.8),(1371.1,1095.6),(1370.7,1094.4),(1370,1092),(1369,1089),(1369,1085)]),
'up2':LineString([(1371,1103),(1369.5,1106),(1367.6,1107),(1366.5,1107.9),(1365,1109)]),
'north':LineString([(1369,1089),(1367.5,1083),(1366,1078)]),'low':LineString([(1369,1114),(1357,1129)])}
for n,q in PATHS.items(): 
    x=q.intersection(rock); print(n,round(x.length,2),[[round(c,1) for c in g.bounds] for g in getattr(x,'geoms',[x])] if x.length else '')
b=(1346,1070,1378,1146); z=28
im=base(b,z)
for n in TK: outline(im,F[n],b,z,(0,0,0),3)
outline(im,G,b,z,(255,0,255),3)
for q in PATHS.values(): outline(im,q,b,z,(255,255,255),2)
im.save('scratch/i.png'); im.crop((0,0,im.size[0],im.size[1]//2)).save('scratch/i0.png'); im.crop((0,im.size[1]//2,*im.size)).save('scratch/i1.png')
for w in (.5,.75,1,1.2,1.5):
    print(w,'narrow rock area',round(rock.difference(rock.buffer(-w/2+.001).buffer(w/2+.05)).area,1))
