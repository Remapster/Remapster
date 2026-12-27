import re
p='out/drawing.svg'; s=open(p).read()
for i in ['floor-15','floor-17','wall-48','wall-49','floor-21','floor-23','wall-51','wall-52','floor-32','wall-54','wall-55']:
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%i,'',s); assert n==1,i
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('L1126,928 L1139,928 L1139,912 L1165,912 L1165,928 L1178,928','L1126,928 L1178,928')
w='<path id="wall-16" data-layer="walls" class="rm-s-wall_built" d="M520,1022 L533,1009 L540,1018"/>\n'
r(w,w[:-4]+' L554,1026"/>\n' if 0 else w.replace('L540,1018"','L540,1018 L554,1026"'))
open(p,'w').write(s)
