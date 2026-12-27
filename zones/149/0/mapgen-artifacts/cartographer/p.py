s=open('scratch/draw.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("B(900,640,1016,760)","B(955,640,1016,760)")
r("L[opn(cls(terr,1.5),1.5)&~(L==MAIN)]=TERR","terr&=~B(1236,1036,1266,1054); L[opn(cls(terr,1.5),1.5)&~(L==MAIN)]=TERR; L[B(1240,1036,1262,1054)&(hz<30)]=MAIN")
r("t=opn(cls(top,2),1.5)","top&=~((X<1032)&(Y>1052)&(Y<1100)&~(hu>6.5)); t=opn(cls(top,2),1.5)")
r("# tunnels off","""import json
from PIL import Image as I2
_j=json.load(open('heightmap.under.json'))['height'];_a=np.asarray(I2.open('heightmap.under.webp').convert('RGBA'))[Y0*2:Y0*2+H,X0*2:X0*2+W];hu=_j['min']+_a[...,0]/255*(_j['max']-_j['min']); hu[_a[...,3]==0]=0
# tunnels off""")
r("&B(1285,784,1345,829.5)]=CTX","""&B(1285,784,1329,829.5)]=CTX
from PIL import Image as I3,ImageDraw as D3
def poly(p,k):
    im=I3.new('L',(W,H)); D3.Draw(im).polygon([((x-X0)*K,(y-Y0)*K) for x,y in p],fill=1); L[np.asarray(im)>0]=k
poly([(919,942),(930,942),(931,979),(918,979)],CTX)
poly([(1047,1391),(1058,1391),(1059,1428),(1046,1428)],CTX)
poly([(1239,1200),(1250,1200),(1251,1237),(1238,1237)],CTX)
poly([(1427,855),(1427,866),(1390,867),(1390,854)],CTX)
poly([(1103,1071),(1109,1075),(1113,1085),(1114,1104),(1104,1104),(1104,1079)],CTX)
""")
r("np.array(polys),3.2)","np.array(polys),3.6)")
r("from PIL import Image,ImageDraw\nZ=2","""
name={}
def group(i):
    p=S[i];c=p.representative_point();k=labs[i];b=p.bounds
    if k==1: return 'north-west' if b[0]<700 and b[1]<800 else 'north-pool' if b[3]<800 else 'east' if b[2]>1400 else 'south-west'
    if k==2: return 'abbey-hill' if b[0]<1100 else 'devils-finger-way'
    if k in(3,6): return 'abbey-hill'
    if k==9: return 'cavern-mouths' if b[1]>=840 else 'east'
    if k==7: return 'east'
    return 'river'
def hd(a,b,i):
    p=S[i];m=np.array([(a[0]+b[0])/2,(a[1]+b[1])/2]);d=np.array([b[1]-a[1],a[0]-b[0]],float);d/=np.hypot(*d) or 1
    q=m+4*d
    if not p.contains(shapely.Point(q)): q=m-4*d
    return hz[int(np.clip((q[1]-Y0)*K,0,H-1)),int(np.clip((q[0]-X0)*K,0,W-1))]
G=defaultdict(list)
for (a,b),v in seg.items():
    ks=sorted((labs[i],i) for i in v); k=tuple(x for x,_ in ks)
    if len(k)==1:
        if k[0]==9: continue
        if k[0] in(4,5) and (a[0]==b[0]) and (abs(a[0]-1016)<3 and a[1]<760 or abs(a[0]-521)<3 and a[1]<960): continue
        G[(group(ks[0][1]) if k[0]!=8 else 'wells','rm-s-wall','o')].append((a,b))
    elif k[1]==9 or (len(v)==2 and k[0]==k[1]): continue
    else:
        g=group(ks[0][1])
        if 5 in k and k!=(5,8):
            if k==(4,5): G[('river','rm-s-water_edge','b')].append((a,b))
            else: G[(g,'rm-s-wall','b')].append((a,b))
        else: G[(g,'rm-s-wall','k%d%d'%k)].append((a,b))
out=defaultdict(list)
def d(c,close): 
    return 'M'+' L'.join('%d,%d'%q for q in (c[:-1] if close else c))+(' Z' if close else '')
cnt=0
for (g,cl,t),sg in G.items():
    m=linemerge(MultiLineString(sg)); 
    for l in (m.geoms if hasattr(m,'geoms') else [m]):
        c=[tuple(map(int,q)) for q in l.coords]
        klass=cl
        if t in('k14',):
            hh=[hd(a,b,next(i for i in seg[tuple(sorted((a,b)))] if labs[i]!=4)) for a,b in zip(c,c[1:])]
            print(g,c[0],c[-1],round(l.length),np.round(hh,1)); 
            if np.median(hh)<-2.2: klass='rm-s-water_edge'
        cnt+=1; pre='ledge' if t in('k17','k12','k23','k26','k36') else 'wall'
        out[g].append((1,f'<path id="{pre}-{900+cnt}" class="{klass}" data-layer="walls" d="{d(c,c[0]==c[-1])}"/>'))
for i,(p,k) in enumerate(zip(S,labs)):
    if k in(4,7,8): continue
    dd=' '.join(d([tuple(map(int,q)) for q in r.coords],True) for r in [p.exterior,*p.interiors])
    ex=''
    if k==9: ex=' data-covered="no"' if p.bounds[1]<840 else ' data-covered="yes"'
    out[group(i)].append((0,f'<path id="floor-{i+1}" class="rm-f-floor_field" data-layer="{"context" if k==9 else "floor-L0"}"{ex} fill-rule="evenodd" d="{dd}"/>'))
L1=json.load(open('scratch/l1.json'))
for g,el in L1: out[g].append((2,el))
names={'north-west':'North-west camp','north-pool':'North pool','east':'East camps','south-west':'South-west camps','abbey-hill':'Abbey hill',"devils-finger-way":"Way to Devil's Finger",'cavern-mouths':'Tunnels to Monastic Cavern','river':'River','wells':'Wells'}
head=open('drawing.svg').read().split('</defs>')[0]+'</defs>\\n'
for g in names:
    head+=f'<g id="{g}" data-name="{names[g]}">\\n'+'\\n'.join(e for _,e in sorted(out[g],key=lambda t:t[0]))+'\\n</g>\\n'
open('out/drawing.svg','w').write(head+'</svg>\\n')
from PIL import Image,ImageDraw
Z=2""")
open('scratch/draw.py','w').write(s)
