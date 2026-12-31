A=[(420,818),(489,756),(579,737),(667,765)]
NE=[(667,765),(674,788),(665,799),(649,820),(642,838),(646,847),(654,851),(672,846),(696,833),(707,825),(729,834)]
E=[(729,834),(750,930)]
N=[(750,930),(1662,1226),(1658,1238)]
S=[(1641,1294),(1637,1304),(725,1008)]
SE=[(725,1008),(651,1074)]
SP=[(651,1074),(629,1068),(623,1055),(613,1031),(600,1015),(591,1014),(583,1019),(579,1038),(579,1078),(561,1093)]
SW=[(561,1093),(473,1065),(411,996),(392,906)]
W=[(392,906),(407,890),(422,891),(449,894),(468,891),(473,883),(473,874),(460,861),(436,847),(423,838),(420,818)]
d=lambda p:'M'+' L'.join('%d,%d'%q for q in p)
w=lambda i,p:'<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>\n'%(i,d(p))
pts=[]
for s in (A,NE,E,N,S,SE,SP,SW,W):
    for q in s:
        if not pts or pts[-1]!=q: pts.append(q)
if pts[-1]==pts[0]: pts.pop()
o='<g id="arena" data-name="Arena">\n<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="%s Z"/>\n'%d(pts)
for i,s in (('wall-ta1d01',A),('wall-ta64ce',NE),('wall-t1881d',E),('wall-td2e6d',SE),('wall-t15756',SP),('wall-ta4887',SW),('wall-ta5316',W)): o+=w(i,s)
o+='</g>\n<g id="corridor" data-name="Corridor">\n<path id="floor-2" class="rm-f-floor_built" data-layer="context" data-covered="yes" d="M1658,1238 L1704,1253 L1687,1309 L1641,1294 Z"/>\n'
o+=w('wall-tde919',N)+w('wall-t5df40',S)+'</g>\n'
f='out/drawing.svg';t=open('drawing.svg').read()
open(f,'w').write(t.replace('</svg>',o+'</svg>'))
