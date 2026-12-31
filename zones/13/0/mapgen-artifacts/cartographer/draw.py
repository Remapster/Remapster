p='out/drawing.svg'
s=open('drawing.svg').read()
F=lambda i,l,c,d,x='':f'<path id="{i}" class="{c}" data-layer="{l}" d="{d}"{x}/>\n'
def P(pts,z=False): return 'M'+' L'.join(f'{a},{b}' for a,b in pts)+(' Z' if z else '')
tn=[(869,963),(885,962),(905,960),(925,961),(945,958),(960,961),(981,967),(995,963)]
ts=[(869,1005),(884,1005),(905,999),(925,997),(940,997),(965,1003),(995,1007)]
cn=[(805,967),(822,961),(838,962),(869,963)]
cs=[(805,1006),(818,1002),(835,1004),(869,1005)]
B,W='rm-s-wall_built','rm-s-wall'
U=' data-unreached="1"'
dn=[(995,963),(995,945),(1174,945),(1174,962),(1292,962)]
ds=[(995,1007),(995,1023),(1174,1023),(1174,1006),(1292,1006)]
col=[(1381,984),(1386,967),(1397,954),(1414,951),(1436,957),(1445,967),(1447,985),(1444,1001),(1432,1014),(1415,1018),(1405,1016),(1398,1013),(1385,1001)]
outer=[(1292,962),(1326,962),(1330,956),(1360,931),(1402,906),(1435,906),(1462,920),(1484,938),(1500,954),(1508,954),(1508,962),(1532,962),(1532,1017),(1506,1017),(1509,1036),(1435,1050),(1407,1050),(1405,1016)]
west=[(1292,1006),(1338,1006),(1334,1019),(1358,1034),(1385,1001)]
gap=[(1436,957),(1463,975),(1463,1007),(1432,1014)]
g='<g id="tunnel" data-name="Tunnel">\n'
g+=F('floor-1','context','rm-f-floor_field',P(cn+cs[::-1],1))
g+=F('floor-2','floor-L1','rm-f-floor_field',P(tn+ts[::-1],1))
g+=F('wall-1','walls',W,P(tn))+F('wall-2','walls',W,P(ts))+'</g>\n'
g+='<g id="deck" data-name="Deck">\n'
g+=F('floor-3','floor-L1','rm-f-floor_built',P(dn+ds[::-1],1))
g+=F('wall-3','walls',B,P(dn))+F('wall-4','walls',B,P(ds))
g+=F('wall-5','walls',B,P([(1292,962),(1292,1006)]))+'</g>\n'
g+='<g id="deck-column" data-name="Deck round the column">\n'
g+=F('floor-4','floor-L1','rm-f-floor_built',P(outer+col[9:7:-1]+gap[2:0:-1]+col[4::-1]+west[::-1],1))
g+=F('wall-6','walls',B,P(outer),U)+F('wall-7','walls',B,P(west),U)
g+=F('wall-8','walls',B,P(gap+col[7:4:-1],1),U+' data-pit="1"')
g+=F('wall-9','walls',W,P(col[8:]+col[:5]),U)+'</g>\n'
open(p,'w').write(s.replace('</svg>',g+'</svg>'))
