import re
p='out/drawing.svg'; s=open(p).read()
g=lambda i: re.search(r'<path id="%s"[^>]*/>'%i,s).group(0)
P='<path id="%s" data-layer="%s" class="rm-s-trail" d="%s"/>'
for i,h,a,b in(('wall-tdd034','wall-3','M936,922 L966,922','M966,922 L979,924 L1005,929'),('wall-t44888','wall-4','M936,934 L966,934','M966,934 L980,936 L992,943')):
    s=s.replace(g(i),P%(i,'walls',a)+'\n'+P%(h,'walls-hidden',b))
for i in('wall-t28436','wall-6'): s=s.replace(g(i),g(i).replace('data-layer="walls"','data-layer="walls-hidden"'))
open(p,'w').write(s)
