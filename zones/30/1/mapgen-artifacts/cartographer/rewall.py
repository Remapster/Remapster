import re,math
p='out/drawing.svg'; s=open(p).read(); old=open('scratch/r1-a.svg').read()
P=lambda t:[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',t)]
get=lambda t,i:re.search(rf'<path id="{i}"[^>]*? d="([^"]*)"',t)[1]
D=lambda c,z=False:'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if z else '')
def put(i,d):
    global s
    s=s.replace(f' d="{get(s,i)}"',f' d="{d}"') if get(s,i)!=d else s
put('wall-1',D(P('M'+get(s,'floor-1').split('M')[1]),True))
for w,f in(('wall-3','floor-2'),('wall-51','floor-23')):
    o=P(get(old,w)); r=P(get(s,f)); a,b=o[1],o[-2]     # both lie on the ring
    if w=='wall-51': a=o[0]
    print(w,a in r,b in r)
    i,j=r.index(a),r.index(b); n=len(r)
    fw=[r[(i+k)%n] for k in range((j-i)%n+1)]; bw=[r[(i-k)%n] for k in range((i-j)%n+1)]
    mid=set(o); c=max((fw,bw),key=lambda q:len(mid&set(q)))
    if w=='wall-51': c=min((q for q in(fw,bw) if (850,894) in q or (853,907) in q),key=len)
    c=([] if c[0]==o[0] else [o[0]])+c+[o[-1]]; put(w,D(c)); print(w,len(o),len(c),c[0],c[-1])
open(p,'w').write(s)
