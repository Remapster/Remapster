import re
s=open('walls.svg').read()
for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',s):
    p=re.findall(r'-?[\d.]+,-?[\d.]+',m[2])
    if len(p)>12: print(m[1],len(p),p[0],p[-1],'closed' if 'Z' in m[2].upper() else '')
