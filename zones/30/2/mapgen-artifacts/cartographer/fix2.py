import re
p='out/drawing.svg';s=open(p).read()
def area(t):
    q=[tuple(map(int,x.split(','))) for x in t.split(' L')];return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))/2
m=re.search(r'<path id="floor-6"[^>]*? d="([^"]*)"',s);print(m[0][:140])
parts=[x.strip() for x in re.findall(r'M([^MZ]+)Z',m[1])];print([area(x) for x in parts])
if area(parts[0])*area(parts[1])>0: parts[1]=' L'.join(reversed(parts[1].split(' L')))
s=s.replace(m[1],' '.join(f'M{x} Z' for x in parts));open(p,'w').write(s)
for i,d in re.findall(r'<path id="(floor-\d+)"[^>]*? d="([^"]*)"',s):
    a=[area(x.strip()) for x in re.findall(r'M([^MZ]+)Z',d)]
    if len(a)>1: print(i,a)
