import re
p='out/decor.svg';s=open(p).read()
def st(i,x,y,k,m):
    global s
    w,h=44*k,52*k
    n='<use id="%s" data-layer="decorations" href="#rm-tree" x="%.1f" y="%.1f" width="%.1f" height="%.1f"%s/>'%(i,x-22*k,y-50*k,w,h,' transform="translate(%d 0) scale(-1 1)"'%(2*x) if m else '')
    s,c=re.subn(r'<use id="%s"[^>]*/>'%i,n,s);assert c==1
st('tree-4',1038,1296,.95,0)
st('tree-5',1062,1332,1,0)
st('tree-6',1088,1366,1.05,1)
open(p,'w').write(s)
