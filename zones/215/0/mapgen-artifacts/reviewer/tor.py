import sys,re,os
sys.path.insert(0,os.getcwd())
import numpy as np, measure
from PIL import Image,ImageDraw
from scipy import ndimage as nd
U0,V0,U1,V1=1246,1022,1384,1184;K=16
W,Hh=(U1-U0)*K,(V1-V0)*K
def d2mask(d):
    m=np.zeros((Hh,W),bool)
    for sub in re.findall(r'M[^M]+',d):
        toks=re.findall(r'[MLHVZ]|-?[\d.]+',sub)
        pts=[];c='M';i=0;x=y=0
        while i<len(toks):
            if toks[i] in 'MLHVZ': c=toks[i];i+=1;continue
            if c in 'ML': x,y=float(toks[i]),float(toks[i+1]);i+=2
            elif c=='H': x=float(toks[i]);i+=1
            elif c=='V': y=float(toks[i]);i+=1
            pts.append(((x-U0)*K,(y-V0)*K))
        if len(pts)<3: continue
        im=Image.new('1',(W,Hh));ImageDraw.Draw(im).polygon(pts,fill=1)
        m^=np.array(im)
    return m
def paths(f):
    s=open(f).read();r={}
    for t in re.findall(r'<path[^>]*>',s):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',t))
        if 'id' in a and 'd' in a:r[a['id']]=a['d']
    return r,s
dr,s=paths('drawing.svg');de,_=paths('decor.svg')
tor=re.search(r'<g id="parradamo-tor".*?</g>',s,re.S).group(0)
tid=re.findall(r'id="(floor-\d+)"',tor)
F=np.zeros((Hh,W),bool);own={}
for t in tid: own[t]=d2mask(dr[t]);F|=own[t]
G=d2mask(dr['floor-200'])
C=np.zeros_like(F)
for k in de:
    if k.startswith('cliff-') and k!='cliff-faces':C|=d2mask(de[k])
R=d2mask(de['cliff-faces']);WE=d2mask(de['ways-east'])
def hts(L):
    r=measure.heights(L,U0,V0,U1,V1);return r
hs=np.stack([hts(L)[0] for L in measure.all_layers()])
top=np.nanmax(np.where(np.isnan(hs),-999,hs),0);top[top<-900]=np.nan
f4=np.isfinite(top)
def dn(m): return m.reshape(m.shape[0]//4,4,m.shape[1]//4,4).mean((1,3))
Fd,Gd,Cd,Rd=dn(F),dn(G),dn(C),dn(R)
u=lambda c:U0+c/4; v=lambda r:V0+r/4
torbox=np.zeros(top.shape,bool);
def comps(m,mn,extra=None):
    l,n=nd.label(m,np.ones((3,3)));out=[]
    for i,sl in enumerate(nd.find_objects(l),1):
        k=(l[sl]==i);a=k.sum()/16
        if a>=mn:
            e='' if extra is None else extra(sl,k)
            out.append((a,f"{a:.1f}px2 ({u(sl[1].start):.1f},{v(sl[0].start):.1f})-({u(sl[1].stop):.1f},{v(sl[0].stop):.1f}) {e}"))
    for a,t in sorted(out,reverse=True)[:40]:print('  ',t)
