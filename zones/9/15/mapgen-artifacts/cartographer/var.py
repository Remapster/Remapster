import sys,re
s=open('scratch/base2.svg').read()
v=sys.argv[1]
def setd(i,d):
    global s
    s=re.sub(r'(id="%s"[^>]* d=")[^"]*'%i,lambda m:m.group(1)+d,s)
def add(x):
    global s
    k=s.index('</g>',s.index('id="hall"')); s=s[:k]+x+'\n'+s[k:]
def wall(i,d): add('<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'%(i,d))
if 'A' in v:
    Y=1068
    setd('floor-10',f'M902,838 L1146,838 L1146,1037 L1115,1037 L1115,{Y} L1146,{Y} L1146,1082 L902,1082 L902,{Y} L933,{Y} L933,1037 L902,1037 Z')
    setd('floor-14',f'M902,1037 L933,1037 L933,{Y} L902,{Y} Z'); setd('floor-15',f'M1115,1037 L1146,1037 L1146,{Y} L1115,{Y} Z')
if 'C' in v:
    wall('ledge-5','M933,1037 L933,1082'); wall('ledge-6','M1115,1037 L1115,1082')
open('out/drawing.svg','w').write(s)
m=re.match(r'G(\d+)$',v)
if m:
    e=933+int(m.group(1)); f=2048-e
    s=open('scratch/base2.svg').read()
    setd('floor-10',f'M902,838 L1146,838 L1146,1037 L1115,1037 L1115,1050 L{f},1050 L{f},1082 L{e},1082 L{e},1050 L933,1050 L933,1037 L902,1037 Z')
    p=s
    s=s.replace('L1146,942 L1146,1037 L1115,1037 L1115,991','L1146,942 L1146,1082 L1115,1082 L1115,991').replace('L933,991 L933,1037 L902,1037 L902,942','L933,991 L933,1082 L902,1082 L902,942')
    assert s!=p
    setd('floor-14',f'M933,1050 L{e},1050 L{e},1082 L933,1082 Z'); setd('floor-15',f'M1115,1050 L{f},1050 L{f},1082 L1115,1082 Z')
    setd('ledge-te8450',f'M{e},1050 L933,1050 L933,991 L979,991'); setd('ledge-t4c8bd',f'M{f},1050 L1115,1050 L1115,991 L1069,991')
    open('out/drawing.svg','w').write(s)
if v=='H':
    pass
    s=open('out/drawing.svg').read()
    setd('floor-10','M902,838 L1146,838 L1146,1037 L1115,1037 L1115,1050 L933,1050 L933,1037 L902,1037 Z')
    setd('floor-14','M933,1050 L1115,1050 L1115,1082 L933,1082 Z')
    s=re.sub(r'<path id="floor-15".*\n','',s)
    setd('ledge-te8450','M1024,1050 L933,1050 L933,991 L979,991'); setd('ledge-t4c8bd','M1024,1050 L1115,1050 L1115,991 L1069,991')
    open('out/drawing.svg','w').write(s)
