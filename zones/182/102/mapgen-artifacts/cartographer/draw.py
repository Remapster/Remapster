import math
B,N='rm-s-wall_built','rm-s-wall'
def arc(a0,a1,n=6):
    return [(round(1152+77*math.cos(math.radians(a0+(a1-a0)*i/n))),round(1328+77*math.sin(math.radians(a0+(a1-a0)*i/n)))) for i in range(n+1)]
# clockwise ring in pieces: area, id, class, points
R=[
('north-hall','wall-1',B,[(948,765),(948,611),(1045,611)]),
('north-hall','wall-2',N,[(1045,611),(1056,620),(1069,630),(1088,636),(1091,646),(1098,650),(1101,662)]),
('north-hall','wall-t687e3',B,[(1101,662),(1101,739),(1181,739),(1181,751),(1173,755),(1169,765),(973,765)]),
('main-hall','wall-3',B,[(973,765),(973,1123),(1042,1123),(1042,1149),(973,1149),(973,1251)]),
('round-chamber','wall-4',B,[(973,1251)]+arc(-90,0)+[(1230,1349)]),
('round-chamber','wall-ta13bb',N,[(1230,1349),(1218,1361),(1209,1373),(1203,1392),(1194,1396),(1190,1402),(1178,1405)]),
('round-chamber','wall-5',B,[(1178,1405)]+arc(90,180)+[(1075,1277),(973,1277)]),
('main-hall','wall-6',B,[(973,1277),(877,1277)]),
('main-hall','wall-t5aed4',N,[(877,1277),(870,1273),(864,1263),(864,1250),(857,1238),(850,1232),(838,1234),(819,1226)]),
('main-hall','wall-7',B,[(819,1226),(819,1174),(781,1174),(781,1098),(819,1098),(819,1021),(739,1021),(741,1008),(748,1005),(751,995),(948,995),(948,765)]),
]
ring=[]
for i,(_,_,_,p) in enumerate(R):
    assert p[0]==R[i-1][3][-1],i
    ring+=p[:-1]
sq=lambda x,y:[(x,y),(x+10,y),(x+10,y+10),(x,y+10)]
P=[('wall-t45225',sq(891,1067)),('wall-tddf58',sq(891,1195))]
d=lambda p:'M'+' L'.join(f'{x},{y}' for x,y in p)
G={k:[] for k in('main-hall','north-hall','round-chamber')}
G['main-hall'].append('<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="%s"/>'%' '.join(d(q)+' Z' for q in [ring]+[p for _,p in P]))
for a,i,c,p in R:G[a].append(f'<path id="{i}" class="{c}" data-layer="walls" d="{d(p)}"/>')
for i,p in P:G['main-hall'].append(f'<path id="{i}" class="{B}" data-layer="walls" d="{d(p)} Z"/>')
s=open('drawing.svg').read()
g=''.join(f'<g id="{k}" data-name="{k.replace("-"," ").title()}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in G.items())
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
