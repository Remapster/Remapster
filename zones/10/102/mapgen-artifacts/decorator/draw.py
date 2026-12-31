import re
p='out/decor.svg'; t=open(p).read()
def lines(pre,x0,x1,ys): return ''.join(f'<path id="{pre}-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{x0},{y} L{x1},{y}"/>\n' for i,y in enumerate(ys))
def put(g,s):
    global t
    t,n=re.subn(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+s+m[2],t,flags=re.S); assert n==1
hall=list(range(1058,943,-6))
put('chamber',lines('step-hall',979,1069,[y for y in hall if y>=1027]))
put('way-out',lines('step-way',979,1069,[y for y in hall if y<1027]))
put('platform',lines('step-platform',1008,1040,[1455,1461,1466,1472,1478,1483,1489,1494,1500,1505]))
open(p,'w').write(t)
