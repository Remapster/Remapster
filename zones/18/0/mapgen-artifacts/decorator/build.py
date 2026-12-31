import sys,re,json; sys.path.insert(0,'scratch')
from grid import *
FIX={6:tuple(map(int,sys.argv[1].split(',')))} if len(sys.argv)>1 else {}
n=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
out=[]
for i,(c,X,Y,k,w,m,d) in enumerate(E):
    if i in FIX: X,Y=FIX[i]
    ax,ay,W,H=S[k]; s=w/W; t=[]
    if d: t.append(f'rotate({d} {X} {Y})')
    if m: t.append(f'translate({2*X} 0) scale(-1 1)')
    tr=f' transform="{" ".join(t)}"' if t else ''
    out.append(f'<use id="grid-edge-{i+1}" data-layer="decorations" href="#rm-grid-edge-{k}" x="{n(X-ax*s)}" y="{n(Y-ay*s)}" width="{w}" height="{n(H*s)}"{tr}/>')
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<g id="spire-of-dem".*?</g>\n','',s,flags=re.S); s=re.sub(r'<g id="grid-signs".*?</g>\n','',s,flags=re.S)
g='<g id="spire-of-dem" data-name="Spire of Dem">\n<use id="spire" data-layer="landmarks" href="#rm-spire" x="1052.5" y="1107" width="71" height="85"/>\n</g>\n'
g+='<g id="grid-signs" data-name="Grid signs">\n'+'\n'.join(out)+'\n</g>\n'
s=s.replace('</svg>',g+'</svg>'); open(p,'w').write(s)
