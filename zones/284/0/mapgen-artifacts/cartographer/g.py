P='out/drawing.svg'
s=open(P).read()
def p(pts,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
hall=[(1148,758),(988,715),(832,757),(717,872),(675,1028),(717,1184),(832,1299),(988,1341),(1144,1299),(1259,1184),(1299,1037),(1301,1028),(1256,867)]
ent=[(1148,758),(1251,655),(1360,763),(1256,867)]
room=[(1256,867),(1382,830),(1428,1003),(1299,1037)]
gal=[(1363,1020),(1314,1216),(1176,1354),(988,1404),(800,1354),(662,1216),(612,1028),(662,840),(800,702),(988,652),(1176,702),(1190,716)]
F='<path id="%s" class="rm-f-floor_built" data-layer="%s" d="%s"/>'
W='<path id="%s" class="rm-s-wall_built" data-layer="walls"%s d="%s"/>'
U=' data-unreached="1"'
g=[('gallery','Gallery',[F%('floor-3','floor-L1',p(gal+[(1148,758)]+hall[1:11],1)),W%('wall-1',U,p(gal))]),
('counter-room','Counter room',[F%('floor-2','floor-L0',p(room+[(1301,1028)],1)),W%('wall-2',U,p(room))]),
('hall','Library hall',[F%('floor-1','floor-L0',p(hall+ent[1:3][::-1],1)),W%('wall-t595ca','',p(hall)),W%('wall-t87c54','',p(ent))])]
body='\n'.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>' for i,n,e in g)
s=s[:s.index('</defs>')+7]+'\n'+body+'\n</svg>\n'
open(P,'w').write(s)
