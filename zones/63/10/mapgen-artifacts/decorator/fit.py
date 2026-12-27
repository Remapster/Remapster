import re
W=dict(re.findall(r'<path id="(wall-\d+)"[^>]*? d="([^"]+)"',open('drawing.svg').read()))
pair=dict(zip(range(1,20),[3,4,8,9,11,13,1,2,5,6,7,18,19,10,12,14,15,16,17]))
s=open('out/decor.svg').read()
def f(m):
    t=m.group(0); i=int(m.group(1)); d=W[f'wall-{pair[i]}']
    if 'Z' not in d: print('open',i,d)
    t=re.sub(r' d="[^"]*"',lambda _:f' d="{d}"',t)
    return t.replace(' rm-s-water_edge','')
s=re.sub(r'<path id="lava-(\d+)"[^>]*>',f,s)
open('out/decor.svg','w').write(s)
