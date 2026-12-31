import json,re
fb=json.load(open('cartographer.feedback.json'))['remarks']
t=next(r for r in fb if r['id']=='spire-ground-plain-floor')['text']
seg=t[t.index('through these points:'):t.index('Draw the same line')]
pts=re.findall(r'\((\d+), (\d+)\)',seg)
assert pts[0]==('1427','1088') and pts[-1]==('1453','1088'),pts
mid=' '.join(f'L{x},{y}' for x,y in reversed(pts[1:-1]))
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub('L1457,1101 L1453,1088Z M1436,1171',f'L1457,1101 L1453,1088 {mid}Z M1436,1171')
sub('L1457,1101 L1453,1088"/>',f'L1457,1101 L1453,1088 {mid}Z"/>')
s,n=re.subn(r'<path id="floor-90"[^>]*/>\n','',s); assert n==1
s,n=re.subn(r'<path id="wall-23"[^>]*/>\n','',s); assert n==1
sub('M1219,1200 L1243,1200','M1219,1200 L1270,1200')
open(p,'w').write(s); print(len(pts))
