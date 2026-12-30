import re
for f in('drawing.svg','original.svg'):
    s=open(f).read()
    m=re.search(r'<path[^>]*id="floor-457"[^>]*>',s);print(f,m and m.group(0)[:500])
