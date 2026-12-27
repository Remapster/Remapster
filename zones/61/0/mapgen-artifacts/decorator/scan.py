import re,glob
from PIL import Image
from shapely.geometry import LineString,box
D=open('drawing.svg').read()
W={}
for m in re.finditer(r'<path id="(wall-\d+|ledge-\d+)" class="([^"]+)"[^>]* d="([^"]+)"',D):
    for sub in m[3].split('M')[1:]:
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if 'Z' in sub:p.append(p[0])
        W.setdefault(m[1],[]).append(LineString(p).buffer(1 if 'trail' in m[2] else 1.5))
obs=[g for v in W.values() for g in v]
def best(rows,xs,ys,name,floor=-99):
    r=[]
    for al in('center','left','right'):
        for x in xs:
            for y in ys:
                b=[]
                for w,t,h in rows:
                    l=x-w/2 if al=='center' else (x if al=='left' else x-w)
                    b.append(box(l,y+t,l+w,y+t+h))
                r.append((round(min(q.distance(g) for q in b for g in obs),1),al,x,y))
    r.sort(reverse=True); print(name,r[:4])
near=[g for g in obs if g.distance(box(430,930,720,1130))==0]; alls=obs; obs=near
best([(152,0,24),(173,44,24),(160,87,25)],range(440,660,1),range(974,1000),'navukgo')
obs=[g for g in alls if g.distance(box(930,690,1240,850))==0]
best([(150,0,28),(172,44,28),(97,88,28)],range(930,1200,2),range(706,716),'alzadaal 3 rows')
ims=[Image.open(f).convert('RGB') for f in sorted(glob.glob('views/texture-overlay.island-*x8-filter-dark.png'))]
s=Image.new('RGB',(1600,800))
for i,m in enumerate(ims):s.paste(m,(i%4*400,i//4*400))
s.save('scratch/huts.png'); print(sorted(glob.glob('views/texture-overlay.island-*x8-filter-dark.png')))
best([(150,0,28),(172,44,28),(97,88,28)],range(1045,1120,1),range(702,722),'alz 3 rows, centre')
def b2(al,xs):
    r=[]
    for x in xs:
        for y in range(702,722):
            b=[]
            for w,t in((150,0),(172,44),(97,88)):
                l=x if al=='left' else x-w if al=='right' else x-w/2
                b.append(box(l,y+t,l+w,y+t+28))
            r.append((round(min(q.distance(g) for q in b for g in obs),1),al,x,y))
    r.sort(reverse=True);print(r[:3])
b2('right',range(1100,1160)); b2('left',range(960,1030)); b2('center',range(1045,1080))
