import re,json,sys
g=int(sys.argv[1])            # first px of the opening in ledge-42; it ends at 920
s=open('scratch/r1-end.svg').read()
s=s.replace(' data-pit="1"','')
for f in ('floor-27','floor-28'):
    s=re.sub(r'(id="%s"[^>]* d="M[^Z]*Z)[^"]*"'%f,r'\1"',s)
rot=lambda q:[(1920-x,2176-y) for x,y in q]; mir=lambda q:[(y-128,x+128) for x,y in q]
d=lambda q,z='':'M'+' L'.join(f'{x},{y}' for x,y in q)+z
e=[(920,1034),(929,1034),(929,1015),(920,1006),(905,1021),(904,1027),(910,1034),(g,1034)]
for i,q in (('ledge-42',e),('ledge-43',mir(e)),('ledge-49',rot(e)),('ledge-50',rot(mir(e)))):
    s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*"'%i,lambda m:m.group(1)+d(q)+'"',s); assert n==1
a=[(914,1000),(920,1006)]; b=[(903,1011),(905,1021)]; w=max(int(x) for x in re.findall(r'id="wall-(\d+)"',s)); f=max(int(x) for x in re.findall(r'id="floor-(\d+)"',s))
for area,t in (('north-west-hall',lambda q:q),('south-east-hall',rot)):
    out=[]
    for m in (lambda q:q,mir):
        f+=1; out.append(f'<path id="floor-{f}" data-layer="floor-L1" class="rm-f-floor_built" d="{d(t(m(a+b[::-1]))," Z")}"/>')
        for l in (a,b):
            w+=1; out.append(f'<path id="wall-{w}" data-layer="walls-hidden" class="rm-s-wall_built" d="{d(t(m(l)))}"/>')
    k=s.index('</g>',s.index(f'<g id="{area}"')); s=s[:k]+'\n'.join(out)+'\n'+s[k:]
    print(area,re.findall(r'id="([^"]*)"',' '.join(out)))
open('out/drawing.svg','w').write(s)
