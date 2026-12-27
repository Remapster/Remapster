import re
s=open('drawing.svg').read()
d=re.search(r'id="floor-1"[^>]*? d="([^"]*)"',s).group(1)
for i,p in enumerate(re.findall(r'M[^Z]*Z?',d)):
    q=[tuple(map(float,a.split(','))) for a in re.findall(r'[-\d.]+,[-\d.]+',p)]
    a=abs(sum(x[0]*y[1]-y[0]*x[1] for x,y in zip(q,q[1:]+q[:1]))/2)
    xs=[x for x,_ in q];ys=[y for _,y in q]
    print(i,len(q),round(a),min(xs),min(ys),max(xs),max(ys)); 
    if a<9000: print('   ',p.strip())
