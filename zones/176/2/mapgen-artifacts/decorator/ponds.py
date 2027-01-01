import re
d=open('drawing.svg').read()
def P(i): return re.search(r'id="%s"[^>]* d="M([^"]*?)( Z)?"'%i,d).group(1).replace('L','').split()
w=P('wall-t73c4f')
def between(a,b):
    i,j=w.index(a),w.index(b); return w[i+1:j] if i<j else w[j+1:i][::-1]
def s(pts):
    o=[]
    for p in pts:
        if not o or o[-1]!=p:o.append(p)
    if o[0]==o[-1]:o.pop()
    return 'M'+' L'.join(o)+' Z'
def ring(a,b,*isl): 
    a,b=P(a),P(b); assert a[-1]==b[0] and b[-1]==a[0]
    return ' '.join([s(a+b)]+[s(P(i)) for i in isl])
a,b,c=P('wall-31'),P('wall-32'),P('wall-33')
n=s(a+between(a[-1],b[0])+b+between(b[-1],c[0])+c+between(c[-1],a[0]))
ponds={'north-chamber':('water.pond-north',n),'west-loop':('water.pond-drop-north',ring('wall-34','wall-35','wall-36')),
'south-hall':('water.pond-drop-middle',ring('wall-37','wall-38','wall-39')),'south-loop':('water.pond-drop-south',ring('wall-40','wall-41','wall-42','wall-43'))}
f='out/decor.svg'; t=open(f).read()
for g,(i,p) in ponds.items():
    t=re.sub(r'\n<path id="%s"[^>]*/>'%re.escape(i),'',t)
    t,k=re.subn(r'(<g id="%s"[^>]*>)'%g,lambda m:m.group(1)+'\n<path id="%s" data-layer="water" class="rm-f-pond" fill-rule="evenodd" d="%s"/>'%(i,p),t); assert k==1
K=.65
import sys
for i,X,Y,r in [('drop-north',894,646,192),('drop-middle',1022,1026,-82),('drop-south',1146,1403.5,112)]:
    u='<use id="%s" data-layer="decorations" href="#rm-one-way" x="%g" y="%g" width="%g" height="%g" transform="rotate(%g %g %g)"/>'%(i,round(X-44*K,2),round(Y-21*K,2),112*K,40*K,r,X,Y)
    t,k=re.subn(r'<use id="%s"[^>]*/>'%i,u,t); assert k==1
open(f,'w').write(t)
