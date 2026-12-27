import re,sys
import shapely, numpy
print(shapely.__version__)
s=open('walls.svg').read()
for m in re.finditer(r'<path id="(wall-t\w+)" class="(\S+)" [^>]*data-trace="(\S+?)"([^>]*?) d="([^"]+)"',s):
    if m[3]!='caves':continue
    subs=m[5].split('M')[1:]
    for q in subs:
        p=re.findall(r'(-?[\d.]+),(-?[\d.]+)',q)
        print(m[1],m[2],len(p),p[0],p[-1],'Z' if 'Z' in q else '')
