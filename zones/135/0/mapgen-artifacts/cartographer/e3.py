import re
p='out/drawing.svg'; s=open(p).read()
b=''.join('<path id="%s" data-layer="walls" class="rm-s-wall_built" data-unreached="1" d="M526,%d L466,%d"/>\n'%(i,y,y) for i,y in(('wall-45',939),('wall-16',950)))
s,n=re.subn(r'(<path id="floor-15"[^>]*/>\n)',lambda m:m[1]+b,s); assert n==1
open(p,'w').write(s)
r=open('out/report.md').read()
r=r.replace('The bridge behind it stays, marked as unreached.','The bridge behind it stays, with paler solid sides.').replace('but the two at the open end of the blocked road.','but the four at the open ends of the blocked road and the bridge.')
open('out/report.md','w').write(r)
