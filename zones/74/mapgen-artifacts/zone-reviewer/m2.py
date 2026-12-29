from PIL import Image,ImageDraw
import glob
S=[(2,'832-704-1344-1344'),(3,'704-832-1344-1344'),(4,'832-704-1344-1344'),(5,'832-704-1344-1344'),(1,'704-704-1344-1344'),(7,'832-704-1216-1216'),(6,'832-704-1344-1088')]
ims=[]
for m,b in S:
    ims.append((m,Image.open(f'maps/{m}/views/map-{b}-x3.png').convert('RGB')))
crop={1:(80,460,1480,1860),2:(0,360,1180,1740),3:(80,160,1480,1360),4:(0,180,1180,1740),5:(0,260,1180,1640),6:(60,160,1100,1100),7:(250,340,920,1260)}
for n,ms in (('a',(1,2,3)),('b',(4,5,6,7))):
    l=[dict(ims)[m].crop(crop[m]) for m in ms]
    W=Image.new('RGB',(sum(i.width+10 for i in l),max(i.height for i in l)))
    x=0
    for i in l: W.paste(i,(x,0)); x+=i.width+10
    W.save(f'scratch/now-{n}.png'); print(W.size)
