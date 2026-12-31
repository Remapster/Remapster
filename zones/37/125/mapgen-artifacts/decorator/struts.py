import re
s=open('out/decor.svg').read()
B=[[(925,1607),(931,1607),(931,1618),(925,1618)],[(911,1574),(908,1579),(899,1574),(902,1569)]]
B.append([(1856-x,y) for x,y in B[1]])
for g,dx in(('west-portal',0),('east-portal',192)):
  for n,b in enumerate(B):
    d='M'+' L'.join(f'{x+dx},{y}' for x,y in b)+' Z'
    s,k=re.subn(rf'(id="{g}-strut-{n+1}"[^>]* d=")[^"]*',lambda m:m[1]+d,s);assert k==1
open('out/decor.svg','w').write(s)
