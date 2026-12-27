import re,math
ring=[(1071,1010),(1074,1003),(1060,988),(1045,974),(1024,976),(1003,974),(988,988),(974,1003),(976,1024),(974,1045),(988,1060),(1003,1074),(1024,1071),(1045,1074),(1060,1060),(1074,1045),(1071,1038)]
N=[(1071,1010),(1108,1009),(1126,1004),(1131,1010),(1251,1010),(1258,1014),(1264,1004),(1270,990),(1284,982),(1288,965),(1291,947),(1304,925),(1318,912),(1340,906),(1363,904),(1368,894),(1375,886),(1388,880),(1396,873),(1394,861),(1394,832)]
NE=[(1422,832),(1422,861),(1420,873),(1428,880),(1442,886),(1453,904),(1477,906),(1490,911),(1502,888),(1522,882),(1600,882)]
E=[(1600,910),(1522,911),(1509,922),(1520,934),(1526,955),(1526,965),(1520,984),(1508,997),(1520,1010),(1600,1010)]
SE=[(1600,1038),(1522,1038),(1502,1032),(1493,1010),(1485,1008),(1467,1016),(1449,1031),(1422,1040),(1424,1046),(1415,1065),(1400,1082),(1396,1104),(1384,1124),(1392,1138),(1472,1138)]
S=[(1472,1166),(1388,1166),(1374,1160),(1366,1140),(1357,1136),(1331,1136),(1322,1140),(1314,1160),(1300,1166),(1216,1166)]
SW=[(1216,1138),(1296,1138),(1304,1124),(1292,1104),(1288,1083),(1286,1069),(1270,1058),(1264,1044),(1258,1034),(1251,1038),(1131,1038),(1126,1044),(1108,1039),(1071,1038)]
hole=[(round(1024+19*math.cos(i*math.pi/8)),round(1024+19*math.sin(i*math.pi/8))) for i in range(16)]
p=lambda q,z='':'M'+' L'.join(f'{x},{y}' for x,y in q)+z
def fl(i,l,d): return f'<path id="{i}" class="rm-f-floor_field" data-layer="{l}" fill-rule="evenodd" d="{d}"/>'
def wl(i,d,x=''): return f'<path id="{i}" class="rm-s-wall" data-layer="walls"{x} d="{d}"/>'
tower=[fl('floor-tower','floor-L1',p(ring,' Z')+' '+p(hole,' Z')),wl('wall-tower',p(ring)),wl('wall-shaft',p(hole,' Z'),' data-hole="1"')]
hall=[fl('floor-hall','floor-L0',p(N+NE+E+SE+S+SW,' Z'))]+[wl('wall-'+n,p(q)) for n,q in dict(north=N,northeast=NE,east=E,southeast=SE,south=S,southwest=SW).items()]
s=open('out/drawing.svg').read()
s=re.sub(r'<g id=.*</g>\s*(?=</svg>)','',s,flags=re.S)
g=lambda i,n,b:f'<g id="{i}" data-name="{n}">\n'+'\n'.join(b)+'\n</g>\n'
s=s.replace('</svg>',g('hall','Hall and corridors',hall)+g('tower','Tower',tower)+'</svg>')
open('out/drawing.svg','w').write(s)
s=open('out/drawing.svg').read()
for a,b in {'floor-hall':'floor-1','floor-tower':'floor-2','wall-northeast':'wall-2','wall-north':'wall-1','wall-east':'wall-3','wall-southeast':'wall-4','wall-southwest':'wall-6','wall-south':'wall-5','wall-tower':'wall-7','wall-shaft':'wall-8'}.items(): s=s.replace(f'id="{a}"',f'id="{b}"')
open('out/drawing.svg','w').write(s)
# the shaft's curb is an even circle: drawn as built, with 24 points
hole2=[(round(1024+19*math.cos(i*math.pi/12)),round(1024+19*math.sin(i*math.pi/12))) for i in range(24)]
s=open('out/drawing.svg').read().replace(p(hole,' Z'),p(hole2,' Z'))
s=s.replace('id="wall-8" class="rm-s-wall"','id="wall-8" class="rm-s-wall_built"')
open('out/drawing.svg','w').write(s)
