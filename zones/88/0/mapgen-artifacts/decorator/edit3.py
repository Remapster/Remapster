import re
p='out/decor.svg'; t=open(p).read()
def use(i,x,y,s): return f'<use id="watchtower.{i}" data-layer="landmarks" href="#rm-tower" x="{x-15*s:.1f}" y="{y-32*s:.1f}" width="{30*s:g}" height="{34*s:.1f}"/>'
for a in (('i6',1154,792,.9),('f9-west',737.3,1127.6,.9),('h9',1023,1184,.9)):
    t,n=re.subn(rf'<use id="watchtower.{a[0]}"[^>]*/>',use(*a),t); assert n==1
if 'watchtower.e11' not in t:
    t,n=re.subn(r'(<use id="watchtower.f9-west"[^>]*/>)',lambda m:m[1]+'\n'+use('e11',674,1382,.95),t); assert n==1
open(p,'w').write(t)
