"""Writes the water, pond and hills into out/decor.svg from the drawing's coast lines."""
import re
D=open('drawing.svg').read()
def path(i):
    return re.search(r'id="%s"[^>]*? d="([^"]+)"'%i,D).group(1)
az=path('wall-12'); hed=path('wall-11'); islet=path('wall-17'); bay=path('wall-13'); in2=path('wall-16')
sea='M0,0 L2048,0 L2048,2048 L0,2048 L0,1716 '+' '.join('L'+p for p in reversed(re.findall(r'[\d.]+,[\d.]+',az)))+' L0,588 Z'
inlet='M0,599 L64,599 L74,600 L86,606 L85,624 L97,642 L104,674 L104,691 L116,682 L126,694 L140,706 L128,702 L108,703 L90,722 L64,748 L0,748 Z'
def west(d): 
    p=re.findall(r'([\d.]+),([\d.]+)',d); return 'M0,%s '%p[0][1]+' '.join('L%s,%s'%q for q in p)+' L0,%s Z'%p[-1][1]
W=' '.join([sea,hed,islet,inlet,west(in2),west(bay)])
hills={ # foot x, y, scale, mirrored
'hediva-coast':[(1062,756,1.05,0),(1018,834,.95,1),(1118,872,1,0),(1140,892,.92,1),(934,870,1.05,0),(874,918,1,1),(908,918,1.08,0),
 (1100,898,.92,0),(1176,910,.95,1),(1104,966,1,1),(1080,1058,.95,0),(1112,1052,1.08,1),(1212,1022,1,0),(1186,1060,.95,1),
 (892,1098,.95,0),(922,1090,1.08,1),(964,1092,.9,0),(1036,1124,1,1),(854,1130,1,0),(884,1172,.95,1),(912,1166,1.05,0)],
'hollow':[(980,922,.95,1),(1014,980,1.08,0)]}
S=dict((k,[]) for k in ('hollow','north-basin','east-basin','tunnel','hediva-coast','azouph-coast'))
S['hediva-coast'].append('<path id="water-sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%W)
for i,d in ():
    S['azouph-coast'].append('<path id="%s" data-layer="water" class="rm-f-water" d="%s"/>'%(i,d))
S['azouph-coast'].append('<path id="coast-inlet-north" data-layer="decorations" class="rm-s-decoration" d="M64,599 L74,600 L86,606"/>')
S['hollow'].append('<path id="pond" data-layer="water" class="rm-f-pond" d="M1031,842 L1039,844 L1048,842 L1050,850 L1049,856 L1043,859 L1037,860 L1031,856 L1029,850 Z"/>')
S['hollow'].append('<path id="pond-edge" data-layer="water" class="rm-s-water_edge" d="M1048,842 L1050,850 L1049,856 L1043,859 L1037,860 L1031,856 L1029,850 L1031,842"/>')
n=0
for a,l in hills.items():
    for x,y,s,m in l:
        n+=1; w,h=36*s,34*s
        t=' transform="translate(%d 0) scale(-1 1)"'%(2*x) if m else ''
        S[a].append('<use id="hill-%d" data-layer="decorations" href="#rm-hill" x="%.1f" y="%.1f" width="%.1f" height="%.1f"%s/>'%(n,x-18*s,y-32*s,w,h,t))
B=open('decor.svg').read()
for a,l in S.items():
    B=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+''.join(e+'\n' for e in l),B)
open('out/decor.svg','w').write(B)
