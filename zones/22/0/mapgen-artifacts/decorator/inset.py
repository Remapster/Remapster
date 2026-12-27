import re
p='out/decor.svg';s=open(p).read()
def f(m):
    pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m.group(2))]
    cx=sum(x for x,_ in pts)/len(pts);cy=sum(y for _,y in pts)/len(pts)
    import math
    out=[]
    for x,y in pts:
        d=math.hypot(x-cx,y-cy);k=max(0,(d-2)/d) if d else 1
        out.append(f'{cx+(x-cx)*k:.1f},{cy+(y-cy)*k:.1f}')
    return m.group(1)+'M'+' L'.join(out)+' Z"'
s=s.replace('rm-f-rock rm-s-step','rm-f-rock')
s=re.sub(r'(id="rock-fill-[^>]* d=")([^"]+)"',f,s);open(p,'w').write(s)
