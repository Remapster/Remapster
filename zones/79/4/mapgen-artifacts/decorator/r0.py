import re,json
p='out/decor.svg';s=open(p).read()
for i,x,y,k,m in((13,1174,1042,1,0),(14,1194,1063,.95,1)):
    t=' transform="translate(%d 0) scale(-1 1)"'%(2*x) if m else ''
    n='<use id="hill-%d" data-layer="decorations" href="#rm-hill" x="%.1f" y="%.1f" width="%.1f" height="%.1f"%s/>'%(i,x-18*k,y-32*k,36*k,34*k,t)
    s,c=re.subn(r'<use id="hill-%d" [^>]*/>'%i,n,s);assert c==1
open(p,'w').write(s)
