import re
p='out/decor.svg'; s=open(p).read()
# id: (trunk foot x, foot y, width)  size 48x52, anchor 24,50
new={'palm-selbina-3':(1012,1042,51.4,False),'palm-selbina-1':(1059,1051,48,False),'palm-selbina-2':(1036,1074,44.2,True)}
lines=[]
for i,(x,y,w,m) in new.items():
    k=w/48
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    l=f'<use id="{i}" href="#rm-palm" data-layer="decorations" x="{x-24*k:.1f}" y="{y-50*k:.1f}" width="{w:g}" height="{52*k:.1f}"{t}/>'
    s,n=re.subn(rf'<use id="{i}"[^>]*/>',l,s); assert n==1
    print(l)
open(p,'w').write(s)
