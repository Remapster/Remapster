import re,sys
layer=sys.argv[1]
dr=open('drawing.svg').read(); s=open('out/decor.svg').read()
s=re.sub(r'<path id="(pool|lava)\.[^>]*/>\n?','',s)
M={'west-halls':[('lava.west','ledge-t16069')],'south-tunnels':[('lava.south','ledge-t56071')],
'great-hall':[('lava.hall-ne','ledge-431'),('lava.hall-se','ledge-432'),('lava.hall-w','ledge-433'),('lava.round-s','ledge-t39db3'),('lava.round-e','ledge-t4f631')]+[('lava.hall-%d'%i,'ledge-43%d'%(3+i)) for i in (1,2,3,4)]}
for g,l in M.items():
    t=''.join('\n<path id="%s" data-layer="%s" class="rm-f-canopy" d="%s"/>'%(a,layer,re.search(r'id="%s"[^>]* d="([^"]*)"'%b,dr)[1]) for a,b in l)
    s,n=re.subn(r'(<g id="%s"[^>]*>)'%g,lambda m:m[1]+t,s); assert n==1
open('out/decor.svg','w').write(s)
