import re,math,json
F={ # id: outer wall, inner wall, number of treads
'n':([(1062,920),(1067,920),(1088,924),(1094,937),(1096,946)],[(1060,936),(1065,937),(1075,942),(1078,947)],8),
'mid':([(1081,1032),(1081,1042),(1084,1056),(1098,1064),(1110,1064)],[(1095,1030),(1101,1045),(1111,1049)],8),
'w':([(889,1036),(890,1045),(897,1060),(918,1063)],[(905,1036),(910,1042),(925,1048)],7),
'ne':([(1223,1036),(1220,1055),(1205,1062),(1194,1064)],[(1208,1032),(1202,1043),(1194,1048)],7),
'e':([(1272,1032),(1274,1046),(1281,1060),(1296,1065),(1308,1064)],[(1287,1031),(1291,1040),(1310,1048)],8),
'sw':([(1081,1141),(1087,1121),(1097,1113),(1112,1113)],[(1096,1146),(1101,1131),(1112,1128)],7),
's':([(1144,1160),(1148,1183),(1161,1190),(1180,1193)],[(1158,1157),(1164,1169),(1176,1177),(1180,1176)],8),
'se':([(1189,1192),(1203,1191),(1215,1188),(1222,1176),(1225,1160)],[(1188,1175),(1195,1173),(1205,1170),(1209,1159)],8),
'far':([(1209,1144),(1209,1137),(1215,1121),(1226,1114),(1240,1112)],[(1227,1142),(1229,1131),(1238,1128),(1243,1127)],8)}
def at(p,t):
    d=[math.dist(a,b) for a,b in zip(p,p[1:])]; s=t*sum(d)
    for a,b,l in zip(p,p[1:],d):
        if s<=l+1e-9: return a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l
        s-=l
    return p[-1]
o=[]
for k,(u,v,n) in F.items():
    d=''
    for i in range(n):
        a,b=at(u,i/(n-1)),at(v,i/(n-1)); L=math.dist(a,b); e=2/L
        q=lambda t:(round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t))
        (x,y),(X,Y)=q(e),q(1-e); d+=f'M{x},{y} L{X},{Y} '
    o.append(f'<path id="stairs-{k}" class="rm-s-stair" data-layer="stairs" d="{d.strip()}"/>')
def lm(i,d): 
    o.append(f'<path id="{i}" class="rm-f-paper rm-s-building" data-layer="landmarks" d="{d}"/>')
lm('ice-pillar','M744,944 L753,947 L757,956 L753,965 L744,969 L735,966 L731,957 L735,947Z')
lm('frozen-waterfall','M801,887 L797,883 L791,885 L786,891 L785,898 L789,904 L796,909 L804,906 L811,902 L813,898 L812,894 L807,894Z')
A='<use id="{}" href="#rm-one-way" data-layer="decorations" x="{}" y="{}" width="72.8" height="26"{}/>'
o.append(A.format('drop-north',986.4,914.35,''))
o.append(A.format('drop-south',940.4,1041.35,' transform="rotate(180 969 1055)"'))
s=open('out/decor.svg').read()
s=re.sub(r'(<g id="cave"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(o)+'\n'+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)
json.dump([
{"id":"rock-steps","for":["reviewer","cartographer"],"text":"The nine ribbed bends of the tunnels have faint stair lines. The cartographer took them for slopes. The 3D view of the one near (1075, 930) shows rounded treads across the climb, and the others have the same lines in the texture; such lines mean stairs (F-08). The lines are evenly fanned round each bend, not one for each tread. The floor under them is right as it is.","applies_to":{"box":[880,900,1320,1200]}},
{"id":"ice-landmarks","for":["reviewer"],"text":"The pillar of ice at (744, 956) and the frozen waterfall at (800, 896) are drawn although the game map shows neither: they are large solid things in the middle of floor people walk on. The data counts the hollow inside each as floor, but nobody can get in.","applies_to":{"box":[724,868,828,972]}},
{"id":"one-way-drops","for":["reviewer"],"text":"Red arrows cross ledge-1 to the east and ledge-2 to the west, at 65 percent of their size as the tunnel is narrower than the full head. The floor falls about 3.5 yalms at both. Whether people can climb back near (1015, 926) and (969, 1055) is not proven by the data.","applies_to":{"box":[920,908,1064,1076]}},
{"id":"no-labels","for":["reviewer"],"text":"labels.json is empty on purpose: the game map prints only the title, the map has no exits, and passages get no name (E-04)."}
],open('out/handoff.json','w'),indent=1)
