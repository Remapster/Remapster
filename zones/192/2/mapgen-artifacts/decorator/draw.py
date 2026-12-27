p='out/decor.svg'; s=open(p).read()
def f(v): return ('%.1f'%v).rstrip('0').rstrip('.')
def path(i,ls): return '<path id="%s" data-layer="stairs" class="rm-s-stair" d="%s"/>\n'%(i,' '.join('M%s,%s L%s,%s'%tuple(map(f,l)) for l in ls))
hall=path('stairs.corridor',[(x,1307.5,x,1316.5) for x in range(648,699,5)])
hall+=path('stairs.machine-n',[(542,y,546,y) for y in (1268,1272,1276)])
hall+=path('stairs.machine-s',[(542,y,546,y) for y in (1348,1352,1356)])
for n,sx,sy in (('nw',-1,-1),('ne',1,-1),('sw',-1,1),('se',1,1)):
    ls=[]
    for k in range(3):
        cx=544+sx*(51-2.9*k); cy=1312+sy*(51-2.9*k)
        ls.append((cx-1.5*sx,cy+1.5*sy,cx+1.5*sx,cy-1.5*sy))
    hall+=path('stairs.machine-'+n,ls)
dw=path('stairs.dwelling',[(843,1050,848,1046),(840,1047,845,1043)])
dome='<circle id="dome" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="480" cy="1504" r="8"/>\n<circle id="dome.opening" data-layer="landmarks" class="rm-s-decoration" cx="480" cy="1504" r="3"/>\n'
for g,t in (('hall',hall),('west-caves',dw),('south-chambers',dome)):
    a=s.index('<g id="%s"'%g); b=s.index('</g>',a); s=s[:b]+t+s[b:]
open(p,'w').write(s)
