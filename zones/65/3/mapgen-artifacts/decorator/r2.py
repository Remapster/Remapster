import re
p='out/decor.svg'; s=open(p).read()
N='M877,912 L883,912 L888,916 L896,919 L906,916 L913,912 L916,912 C916,900 908,893 896,893 C885,893 877,900 877,912 Z'
T={'north':lambda x,y:(x,y),'south':lambda x,y:(x,1920-y),'west':lambda x,y:(y+159,x+96),'east':lambda x,y:(x+256,2049-y)}
for k,t in T.items():
    d=re.sub(r'(\d+),(\d+)',lambda m:'%d,%d'%t(int(m[1]),int(m[2])),N)
    s,n=re.subn(r'(id="house-%s"[^>]* d=")[^"]+'%k,lambda m:m[1]+d,s)
    c=t(896,905)
    s,m=re.subn(r'<circle id="house-dome-%s"[^>]*/>'%k,'<circle id="house-dome-%s" data-layer="landmarks" class="rm-s-decoration" cx="%d" cy="%d" r="6"/>'%(k,*c),s)
    assert n==m==1
open(p,'w').write(s)
