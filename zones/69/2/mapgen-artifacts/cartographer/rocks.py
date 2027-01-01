import re
p='out/drawing.svg'; s=open(p).read()
A=[(1253,684),(1256,685),(1257,688),(1258,691),(1256,694),(1253,694),(1251,690),(1252,687)]
B=[(1241,713),(1243,715),(1244,718),(1243,721),(1243,724),(1240,724),(1239,720),(1239,716)]
sh=lambda P:[(x-384,y+448) for x,y in P]   # the G-9 bend is the same piece of cave
new=''
for i,P in enumerate([A,B,sh(A),sh(B)],2):
    d='M'+' L'.join(f'{x},{y}' for x,y in P)+' Z'
    s=re.sub(r'(id="floor-1"[^>]*? d="[^"]*)"',lambda m:m[1]+' '+d+'"',s)
    new+=f'<path id="wall-{i}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n'
k=s.rindex('</g>'); s=s[:k]+new+s[k:]
open(p,'w').write(s)
