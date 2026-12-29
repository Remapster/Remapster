p='out/drawing.svg'; s=open(p).read()
def setd(i,d):
    import re
    global s
    s,n=re.subn(rf'(id="{i}"[^>]* d=")[^"]*',lambda m:m[1]+d,s); assert n==1
def add(after,items):
    global s
    k=s.index('/>\n',s.index(f'id="{after}"'))+3
    s=s[:k]+''.join(items)+s[k:]
F=lambda i,d:f'<path id="{i}" class="rm-f-floor_built" data-layer="floor-L0" d="{d}"/>\n'
W=lambda i,d:f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n'
add('floor-1',[F('floor-2','M923,855 L929,855 L929,873 L923,873 Z')])
add('floor-9',[F('floor-10','M1075,831 L1093,831 L1093,837 L1075,837 Z')])
add('wall-6',[W('wall-7','M929,855 L923,855'),W('wall-8','M929,873 L923,873')])
add('wall-14',[W('wall-15','M1075,837 L1075,831'),W('wall-16','M1093,837 L1093,831')])
setd('floor-3','M889,855 L923,855 L923,873 L889,873 Z')
setd('floor-11','M1075,797 L1093,797 L1093,831 L1075,831 Z')
open(p,'w').write(s)
