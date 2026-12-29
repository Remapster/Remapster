import re,math
S='walls.svg'
t={m[1]:[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m[2])] for m in re.finditer(r'id="wall-(t\w+)".*? d="([^"]+)"',open(S).read())}
def dp(p,e):
    if len(p)<3: return p
    (ax,ay),(bx,by)=p[0],p[-1]; L=math.hypot(bx-ax,by-ay)
    d=[abs((bx-ax)*(y-ay)-(by-ay)*(x-ax))/L if L else math.hypot(x-ax,y-ay) for x,y in p[1:-1]]
    i=max(range(len(d)),key=d.__getitem__)+1
    return dp(p[:i+1],e)[:-1]+dp(p[i:],e) if d[i-1]>e else [p[0],p[-1]]
E=1.3
def ring(p):
    q=dp(p+[p[0]],E)[:-1]; return q
o=['t780fa','t29102','t03d8d','t8cc16']
a=t['t780fa'];b=t['t29102'][::-1];c=t['t03d8d'][::-1];d=t['t8cc16']
# close the tracer's gaps: each line starts where the one before it ends
a=d[-1:]+a; b=a[-1:]+b; c=b[-1:]+c; d=c[-1:]+d
outer=[dp(x,E) for x in(a,b,c,d)]
isl={k:ring(t[k]) for k in('t1c739','t73d25','tc0168','t24c5a')}
P=lambda p,z='':'M'+' L'.join(f'{x},{y}' for x,y in p)+z
full=[q for s in outer for q in s[:-1]]
floor=P(full,' Z')+' '+' '.join(P(p,' Z') for p in isl.values())
g=['<g id="cavern" data-name="Cavern">',
 f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{floor}"/>']
g+=[f'<path id="wall-{k}" class="rm-s-wall" data-layer="walls" d="{P(p)}"/>' for k,p in zip(o,outer)]
g+=[f'<path id="wall-{k}" class="rm-s-wall" data-layer="walls" d="{P(p," Z")}"/>' for k,p in isl.items()]
s=open('drawing.svg').read().replace('</svg>','\n'.join(g)+'\n</g>\n</svg>')
open('out/drawing.svg','w').write(s)
print(len(full),{k:len(v) for k,v in isl.items()})
