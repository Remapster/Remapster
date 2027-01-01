import re,math
a=math.radians(305.9);d=(math.cos(a),math.sin(a));p=(-d[1],d[0])
o=(860,1270)
for m in re.finditer(r'id="(wall-\w+)".*? d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    print(m[1],' '.join('(%d,%d:t%.0f s%.0f)'%(x,y,(x-o[0])*d[0]+(y-o[1])*d[1],(x-o[0])*p[0]+(y-o[1])*p[1]) for x,y in pts))
