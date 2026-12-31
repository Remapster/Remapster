import re,sys
s=open('out/drawing.svg').read()
for name,(a,b,c,d) in {'F6':(740,715,795,765),'K6':(1360,770,1410,830)}.items():
    print('==',name)
    for m in re.finditer(r'<path id="([^"]*)"([^>]*) d="([^"]*)"([^>]*)>',s):
        pts=[(int(x),int(y)) for x,y in re.findall(r'(-?\d+),(-?\d+)',m[3])]
        h=[(i,p) for i,p in enumerate(pts) if a<=p[0]<=c and b<=p[1]<=d]
        if h: print(m[1],m[2].strip(),'n',len(pts),h, 'Z' if 'Z' in m[3] else '')
