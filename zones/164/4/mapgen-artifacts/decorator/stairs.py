import re
p='out/decor.svg'; s=open(p).read()
def grp(g,items):
    global s
    body=''.join(f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="{d}"/>\n' for i,d in items)
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)(.*?)(</g>)',lambda m:m[1]+body+m[3],s,count=1,flags=re.S); assert n==1
H=lambda a,b,ys:' '.join(f'M{a},{y} L{b},{y}' for y in ys)
V=lambda a,b,xs:' '.join(f'M{x},{a} L{x},{b}' for x in xs)
def each(name,f,a,b,v): return [(f'{name}-{k+1}',f(a,b,[x])) for k,x in enumerate(v)]
grp('stairs-north', each('stair-top',H,858,870,range(777,794,4))
  +each('stair-mid-west',V,794,806,range(872,891,4))
  +each('stair-mid-east',V,794,806,range(905,922,4))
  +each('stair-low',H,921,934,range(808,829,4)))
grp('west-hall', each('stair-stage-west',H,861,867,(933,937,941))
  +each('stair-stage-mid',H,988,994,(914,918,922)))
grp('east-hall', each('stair-stage-east',H,1180,1186,(998,1002,1006)))
open(p,'w').write(s)
