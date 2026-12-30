import re
exec(open('mapgen-artifacts/feet.py').read().split('W=[]')[0])
b,w=sh['hill']; top=min((p for g in getattr(b,'geoms',[b]) for p in g.exterior.coords),key=lambda p:p[1]); print('peak',top)
s=open('out/decor.svg').read()
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
f=.92; x=1048+top[0]*(1-f); y=913+top[1]*(1-f)
sub('id="rock-mid-3" data-layer="decorations" href="#rm-hill" x="1048.0" y="913.0" width="36.0" height="34.0"',
    f'id="rock-mid-3" data-layer="decorations" href="#rm-hill" x="{x:.1f}" y="{y:.1f}" width="{36*f:.1f}" height="{34*f:.1f}"')
sub('x="681.0" y="1008.8"','x="683.5" y="1008.8"')
sub('x="979.0" y="1159.8"','x="979.0" y="1161.8"')
s,n=re.subn(r'<path id="crag" .*?/>\n<path id="crag-west".*?/>\n<path id="crag-east".*?/>',
 '<use id="crag" data-layer="landmarks" href="#rm-crag" x="1095" y="657" width="146" height="139"/>\n'
 '<polyline id="crystal-ridge-1" data-layer="decorations" class="rm-s-detail" data-chain="crystal-chain" points="1167,591 1167,639"/>',s,flags=re.S)
assert n==1
open('out/decor.svg','w').write(s)
