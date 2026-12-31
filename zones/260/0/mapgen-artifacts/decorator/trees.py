import re
p='out/decor.svg'; s=open(p).read()
s=s.replace('data-tree="canopy"','data-tree="tree-adoulin"')
# foot x, y, scale, mirrored: the feet of the old crowns, canopy.5 8 px west (F001)
T=[(806,858,1,0),(1202,968,.9,1),(1240,987,.95,0),(1207,997,.9,0),(1039,1217,.95,1)]
n=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
for i,(x,y,k,m) in enumerate(T,1):
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    new=f'<use id="canopy.{i}" data-layer="decorations" href="#rm-tree-adoulin" x="{n(x-20.5*k)}" y="{n(y-36*k)}" width="{n(40*k)}" height="{n(38*k)}"{t}/>'
    s,c=re.subn(rf'<use id="canopy\.{i}"[^>]*/>',new,s); assert c==1
open(p,'w').write(s)
