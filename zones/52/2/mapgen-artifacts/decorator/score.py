import re,sys
size={'1':(88,54),'2':(62,41),'3':(32,25)}
labels=[(1082,1394,1308,1461),(1084,969,1346,1013),(1256,1171,1416,1215)]
m=[(1130,1020,1250,1100),(1194,1073,1428,1162),(1260,1223,1384,1306)]
def ov(a,b):
    return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
W={}
for i,d in re.findall(r'id="(thicket-[^"]+)"[^>]* d="([^"]+)"',open('out/decor.svg').read()):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
    W[i]=(min(x for x,y in p),min(y for x,y in p),max(x for x,y in p),max(y for x,y in p))
B=[]
for x,y,w,h in re.findall(r'href="#rm-wood-bush[^>]* x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',open('preview/map.svg').read()):
    x,y,w,h=[4*float(v) for v in (x,y,w,h)]; B.append((x,y,x+w,y+h))
bad=[];tot=0
for i,b in W.items():
    f=max([ov(b,c)/((c[2]-c[0])*(c[3]-c[1])) for c in B]+[0]); tot+=f
    if f<.45: bad.append('%s %.2f'%(i,f))
hit=['label %d,%d'%c[:2] for c in B for l in labels if ov(c,(l[0]-3,l[1]-3,l[2]+3,l[3]+3))>0]
hit+=['mtn %d,%d %.2f'%(c[0],c[1],ov(c,k)/((c[2]-c[0])*(c[3]-c[1]))) for c in B for k in m if ov(c,k)>.25*(c[2]-c[0])*(c[3]-c[1])]
print('%.1f'%(tot-2*len(bad)-1.5*len(hit)),len(B),bad,hit)
