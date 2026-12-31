import re,json
def sm(p):
    s=f"M{p[0][0]},{p[0][1]}"
    for i in range(len(p)-1):
        a=p[max(i-1,0)];b=p[i];c=p[i+1];d=p[min(i+2,len(p)-1)]
        s+=" C%d,%d %d,%d %d,%d"%(round(b[0]+(c[0]-a[0])/6),round(b[1]+(c[1]-a[1])/6),round(c[0]-(d[0]-b[0])/6),round(c[1]-(d[1]-b[1])/6),*c)
    return s
o=[]
def P(i,d,l,c='rm-s-decoration'): o.append(f'<path id="{i}" data-layer="{l}" class="{c}" d="{d}"/>')
L=lambda *q:' '.join('M'+' L'.join(f'{x},{y}' for x,y in s) for s in q)
P('crack.g8',L([(853,1062),(862,1069),(862,1072),(869,1077),(879,1080),(884,1085),(890,1091),(893,1099)],[(862,1072),(854,1072)],[(869,1077),(877,1074),(884,1073),(889,1078),(884,1085)],[(877,1074),(879,1080)],[(889,1078),(895,1077)],[(888,1089),(896,1090)]),'decorations')
P('crack.j9',L([(1243,1082),(1245,1091),(1252,1100),(1257,1104),(1259,1110)],[(1238,1094),(1246,1093)],[(1252,1100),(1248,1102),(1247,1106),(1252,1111),(1259,1109),(1267,1108),(1274,1112),(1281,1120)],[(1247,1106),(1241,1107)],[(1257,1104),(1265,1105),(1267,1108)],[(1274,1112),(1283,1110)]),'decorations')
def B(i,ribs,verts,tail):
    o.append(f'<g id="{i}" data-layer="landmarks">')
    d=' '.join('M%g,%g Q%g,%g %g,%g'%r for r in ribs)
    o.append(f'<path id="{i}.ribs" class="rm-s-decoration" d="{d}"/>')
    o.append(f'<path id="{i}.tail" class="rm-s-decoration" d="{sm(tail)}"/>')
    for n,(x,y) in enumerate(verts): o.append(f'<circle id="{i}.v{n+1}" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="3"/>')
    o.append('</g>')
B('bones.north',[(1010,1285,1005,1292,997,1297),(1016,1289,1014,1297,1007,1303),(1022,1291,1026,1284,1023,1276),(1028,1292,1032,1285,1030,1276),(1034,1292,1038,1286,1037,1278)],
 [(1005,1281),(1010,1285),(1016,1289),(1022,1291),(1028,1292),(1034,1292),(1040,1291)],[(970,1277),(977,1274),(988,1274),(999,1278)])
B('bones.south',[(1052,1387,1060,1383,1062,1374),(1057,1393,1067,1389,1070,1380),(1063,1399,1074,1396,1078,1387)],
 [(1048,1382),(1052,1387),(1056,1392),(1061,1397),(1065,1402),(1069,1407)],[(1075,1412),(1080,1418),(1084,1427)])
st=json.load(open('style/stencils.json'))
def U(n,i,x,y,k=1,m=0):
    w,h=st[n]['size_px'];a,b=st[n]['anchor_px']
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    o.append(f'<use id="{i}" data-layer="decorations" href="#rm-{n}" x="{x-a*k:g}" y="{y-b*k:g}" width="{w*k:g}" height="{h*k:g}"{t}/>')
for j,a in enumerate([(960,1244,.95,0),(990,1264,1,1),(1064,1310,1,0),(1016,1350,1.05,0),(1058,1354,.95,1),(1034,1378,1,0)]): U('palm',f'plant.{j+1}',*a)
for j,a in enumerate([(972,640,1,0),(1012,664,.95,1),(1056,638,1.05,0),(936,692,1,1),(904,718,.95,0),(946,750,1.05,0),(1174,690,1,0),(1198,762,1.05,1),(1184,806,.95,0),(1242,830,1,1)]): U('tree',f'tree.{j+1}',*a)
s=open('decor.svg').read()
s=s.replace('data-name="The gully">\n','data-name="The gully">\n'+'\n'.join(o)+'\n',1)
open('out/decor.svg','w').write(s)
d=json.load(open('labels.json')) if 0 else json.load(open('out/labels.json'))
e=d['labels'][0]; e['arrow'].update(angle=190.0,gap=56,length=84); e['label']['offset']=[-152,-42]
e['note']="exits.json: the exit label compose generates (rid:z080>z073); set above the grid line, at the end of the drawn tunnel"
json.dump(d,open('out/labels.json','w'),indent=2)
