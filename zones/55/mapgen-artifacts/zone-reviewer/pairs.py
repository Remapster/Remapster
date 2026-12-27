import subprocess,glob,os,sys
from PIL import Image,ImageDraw
P=[(1,1088,672,2,704,608),(1,1376,1272,2,992,1208),(1,1056,645,9,800,1285),(2,1236,1170,3,596,850),(2,1270,973,5,822,1165),(2,991,581,6,735,1093),(2,1218,893,6,962,1405),(3,1370,1028,4,1050,1284),(4,992,836,8,928,1348),(4,1065,768,8,1001,1280),(5,977,799,6,1169,1119),(5,1124,821,7,740,1333),(5,1278,840,8,702,1096),(6,1091,735,10,899,1183),(6,1212,992,7,636,1184),(6,584,992,9,968,1184),(6,829,800,9,1213,992),(7,865,901,10,1249,1157),(7,924,1263,8,732,1007),(7,1193,1012,8,1001,756),(7,1400,865,8,1208,609),(9,1339,736,10,763,992),(2,1064,640,6,808,1152)]
from concurrent.futures import ThreadPoolExecutor
def crop(t):
    m,x,y=t
    r=subprocess.run(['./xi','crop','55',str(m),str(x-80),str(y-80),str(x+80),str(y+80),'--zoom','3','--maps','map,walkable'],capture_output=True,text=True)
    f=[l.split('.png')[0]+'.png' for l in r.stdout.splitlines() if 'sheet-' in l]
    if not f: print(t,r.stdout[-300:],r.stderr[-300:])
    return f[0] if f else None
jobs=[(p[0],p[1],p[2]) for p in P]+[(p[3],p[4],p[5]) for p in P]
with ThreadPoolExecutor(4) as ex: R=list(ex.map(crop,jobs))
n=len(P)
for k in range(0,n,4):
    rows=[]
    for i in range(k,min(k+4,n)):
        ims=[Image.open(f).convert('RGB') for f in (R[i],R[i+n]) if f]
        w=sum(a.width for a in ims);h=max(a.height for a in ims)
        o=Image.new('RGB',(w,h),'white');x=0
        for a in ims:o.paste(a,(x,0));x+=a.width
        rows.append(o)
    W=max(r.width for r in rows);o=Image.new('RGB',(W,sum(r.height for r in rows)),'white');y=0
    for r in rows:o.paste(r,(0,y));y+=r.height
    o.save(f'scratch/pairs{k//4}.png');print(o.size)
