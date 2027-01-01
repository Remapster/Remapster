import re
p='out/decor.svg'; s=open(p).read()
ux,uy=.866,.5
def hit(x,y,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    t=((a[0]-x)*dy-(a[1]-y)*dx)/(ux*dy-uy*dx); return x+t*ux,y+t*uy
seg=[]
for i in range(6):
    x,y=1282.7-2.5*i,912.9+4.33*i
    l=hit(x,y,(1283,898),(1256,945)); r=hit(x,y,(1301,893),(1267,951))
    seg.append("M%.1f,%.1f L%.1f,%.1f"%(*l,*r))
new='<g id="tenshodo-way" data-name="Passage to the Tenshodo hall">\n<path id="stairs.tenshodo" data-layer="stairs" class="rm-s-stair" d="'+' '.join(seg)+'"/>\n</g>\n'
assert 'stairs.tenshodo' not in s
s=s.replace('<g id="approaches"',new+'<g id="approaches"',1); open(p,'w').write(s); print(new)
