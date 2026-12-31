import re
p='out/decor.svg';s=open(p).read()
def use(i,X,Y,K,a):
    return f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{X-44*K:.2f}" y="{Y-21*K:.2f}" width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({a} {X} {Y})"/>'
s,n=re.subn(r'<use id="drop-bank"[^>]*/>',use('drop-bank',1346.4,1121.6,.55,135),s);assert n==1
g='<g id="north-west-tunnels" data-name="North-west tunnels">\n'
assert g in s and 'drop-to-map-1' not in s
s=s.replace(g,g+use('drop-to-map-1',704,798,.4,-90)+'\n')
open(p,'w').write(s)
