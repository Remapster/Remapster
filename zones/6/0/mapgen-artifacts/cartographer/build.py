import re
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def d(p,z=''): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+z
# pit, clockwise from its south corner; the cave side is the last three edges
pit=P("892,584 880,562 852,548 836,547 818,533 798,533 788,506 763,478 744,478 727,461 692,461 673,479 586,478 570,490 553,477 553,452 586,423 655,419 673,421 706,410 727,409 756,436 768,440 797,476 816,478 834,490 852,492 872,486 880,510 905,537 934,546 934,567 903,600")
# east and north side, from the pit to the exit
E=[('auto','cave',"934,546 938,533 955,524 974,522 984,535 992,566 996,584 1008,602 1015,617 1008,635"),
('wall-t5cad6','tunnel',"1008,635 1021,646 1029,665 1044,672 1059,690 1061,707 1075,725 1112,759 1114,778 1129,793 1129,813 1117,830 1121,848 1108,883 1114,901 1131,918 1135,971 1129,1006 1112,1042 1114,1059 1095,1077 1095,1094"),
('auto','tunnel',"1095,1094 1131,1130"),
('wall-t4523b','tunnel',"1131,1130 1127,1147 1127,1165 1144,1200 1147,1218 1144,1235 1131,1253 1131,1306 1136,1340"),
('auto','tunnel',"1136,1340 1144,1372 1158,1397 1172,1420 1188,1434"),
('wall-te04a1','tunnel',"1188,1434 1206,1426 1237,1429 1290,1429 1298,1436")]
# west and south side, from the exit back to the pit
W=[('wall-tf2d2d','tunnel',"1298,1501 1290,1499 1237,1500 1217,1507"),
('auto','tunnel',"1217,1507 1196,1510 1160,1505 1144,1506 1124,1499"),
('wall-tb4ead','tunnel',"1124,1499 1093,1471"),
('auto','tunnel',"1093,1471 1080,1454 1074,1436 1066,1397"),
('wall-t66797','tunnel',"1066,1397 1066,1375 1082,1340 1077,1324 1061,1306 1061,1270 1064,1235 1061,1165 1059,1147 1047,1130 1047,1112 1043,1094 1030,1077 1030,1059 1043,1042 1043,1024 1061,1006"),
('auto','tunnel',"1061,1006 1078,989"),
('wall-tad78f','tunnel',"1078,989 1078,971 1061,954 1061,918 1055,883"),
('auto','tunnel',"1055,883 1045,866"),
('wall-t43c77','tunnel',"1045,866 1048,830 1046,813 1064,795 1063,778 1008,725 973,707 955,707 938,690"),
('auto','cave',"938,690 920,675 904,657 901,620 892,584")]
E=[(i,a,P(s)) for i,a,s in E];W=[(i,a,P(s)) for i,a,s in W]
floor=[]
for _,_,p in E+W:
    floor+= [q for q in p if not floor or q!=floor[-1]]
floor+=[(903,600),(934,567)]
ctx=P("1298,1436 1308,1445 1324,1450 1341,1443 1362,1434 1362,1514 1324,1504 1308,1504 1298,1501")
n=[0]
def wall(i,p):
    if i=='auto': n[0]+=1;i=f'wall-{n[0]}'
    return f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>'
g={'tunnel':[f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d(floor,"Z")}"/>'],'cave':[],
'crevasse':[f'<path id="wall-30" class="rm-s-wall" data-layer="walls" data-pit="1" d="{d(pit,"Z")}"/>'],
'way-to-uleguerand':[f'<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="{d(ctx,"Z")}"/>']}
for i,a,p in E+W: g[a].append(wall(i,p))
g['cave'].append(f'<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="{d(P("992,566 992,612 985,632 975,649"))}"/>')
names={'tunnel':'Tunnel','cave':'Cave','crevasse':'Crevasse','way-to-uleguerand':'Way to Uleguerand Range'}
s=open('out/drawing.svg').read();head=s[:s.index('</defs>')+7]
open('out/drawing.svg','w').write(head+'\n'+''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in g.items())+'</svg>\n')
