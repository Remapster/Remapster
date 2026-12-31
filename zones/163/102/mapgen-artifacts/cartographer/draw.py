import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
d=lambda p,z='':'M'+' L'.join('%d,%d'%q for q in p)+z
# north and east side, from the closed west end to the gate
A=P('380,558 433,558 486,567 521,576 553,592 575,611 592,624 626,629 645,641 664,641 700,627 716,623 750,623 768,628 801,645 818,657 836,679 858,702 878,731 890,752 892,768 892,800 887,820 874,850 875,870 886,890 887,906 893,925 906,943 923,961 938,993 941,1012 949,1030 951,1050 957,1080 957,1140 950,1149')
GE=P('950,1149 929,1150 927,1168 927,1192 929,1211 950,1211')
HE=P('950,1211 966,1221 974,1226 976,1245 996,1259 1013,1272')
N=P('1013,1272 1032,1270 1049,1264 1084,1264')
# south and west side
W=P('380,558 380,656 432,656 450,658 487,665 520,674 539,681 560,695 586,716 585,731 573,766 573,800 577,819 585,838 602,859 630,886 650,908 668,923 700,937 716,942 750,942 786,930 800,929 824,958 836,979 842,999 844,1018 851,1034 854,1053 860,1078 860,1140 868,1149')
GW=P('868,1149 890,1150 892,1168 892,1192 890,1211 868,1211 852,1221 842,1224 828,1234')
S=P('828,1234 808,1246 796,1260 789,1282 786,1312 788,1348 800,1368 822,1392 858,1414 890,1430 944,1433 967,1416 980,1395 994,1378 1014,1367 1033,1361 1084,1361')
C=P('1084,1264 1120,1264 1134,1271 1152,1277 1180,1284 1180,1379 1156,1375 1138,1368 1120,1360 1084,1361')
T=P('0,19 -14,15 -18,-1 -12,-11 0,-19 10,-13 19,-2 12,12')
rot=lambda p:(-p[1],p[0])
pil=[]
for m in (1,-1):
    o=(106,-34*m); s=[(x,y*m) for x,y in T]
    for k in range(4):
        pil.append([(732+o[0]+x,784+o[1]+y) for x,y in s]); o=rot(o); s=[rot(p) for p in s]
ids={0:'wall-tb6047',2:'wall-tae1a4'}
def el(i,l,p,c='rm-s-wall',z=''): return f'<path id="{i}" class="{c}" data-layer="{l}" d="{d(p,z)}"/>'
def part(pts,holes=()): return d(pts,' Z')+''.join(' '+d(h,' Z') for h in holes)
def floor(i,l,D): return f'<path id="{i}" class="rm-f-floor_field" data-layer="{l}" fill-rule="evenodd" d="{D}"/>'
ring=A+GE[1:]+HE[1:]+N[1:]+S[::-1]+GW[::-1][1:]+W[::-1][1:-1]
g=lambda i,n,b:f'<g id="{i}" data-name="{n}">\n'+'\n'.join(b)+'\n</g>\n'
out=g('chamber','Ritual Chamber',[floor('floor-1','floor-L0',part(ring,pil)),el('wall-1','walls',A),el('wall-2','walls',W)]+[el(ids.get(k,f'wall-{k+10}'),'walls',p,z=' Z') for k,p in enumerate(pil)])
out+=g('gate','Gate',[el('wall-t1f4e5','walls',GW),el('wall-t2da03','walls',GE)])
out+=g('hall','Hall',[el('wall-t0457f','walls',HE),el('wall-3','walls',N),el('wall-4','walls',S)])
out+=g('exit-den-of-rancor','Way to Den of Rancor',[floor('floor-2','context',part(C))])
f='out/drawing.svg'; s=open(f).read()
s=re.sub(r'(</defs>\n).*(</svg>)',lambda m:m[1]+out+m[2],s,flags=re.S); open(f,'w').write(s)
