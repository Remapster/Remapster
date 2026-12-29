from lib import *
import colorsys
from PIL import ImageFont
def panel(box,Z=8,lo=None,hi=None,tex='L0',names=True,f=SVG):
    h=H('L0',box);h1=H('L1',box)
    if lo is None: lo,hi=np.nanpercentile(h,2),np.nanpercentile(h,98)
    t=np.clip((h-lo)/(max(hi-lo,1)),0,1)
    im=np.zeros(h.shape+(3,),np.uint8)+70
    lut=np.array([[int(255*c) for c in colorsys.hsv_to_rgb(.66*(1-i/255),.55,1)] for i in range(256)],np.uint8)
    ok=np.isfinite(h);im[ok]=lut[(t[ok]*255).astype(int)]
    s=Z//4
    I=Image.fromarray(im).resize((im.shape[1]*s,im.shape[0]*s),0);d=ImageDraw.Draw(I)
    o1=np.isfinite(h1)
    for y,x in zip(*np.nonzero(o1)): d.point((x*s+s//2,y*s+s//2),(0,0,0))
    for a in els(f):
        for p,c in a['subs']:
            q=[((x-box[0])*Z,(y-box[1])*Z) for x,y in p]
            if c:q.append(q[0])
            w=a['data-layer']=='walls'
            xs=[u for u,_ in q];ys=[v for _,v in q]
            if max(xs)<0 or min(xs)>I.width or max(ys)<0 or min(ys)>I.height: continue
            d.line(q,fill=(0,0,0) if w else (255,0,200),width=3 if w else 1)
            if names and w:
                i=[j for j,(u,v) in enumerate(q) if 0<=u<I.width-60 and 0<=v<I.height-10]
                if i:d.text(q[i[len(i)//2]],a['id'][5:],fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
    for g in range(int(box[0]//10*10),int(box[2]),10):
        X=(g-box[0])*Z
        d.line([(X,0),(X,6)],fill=(255,255,255));d.text((X+2,0),str(g),fill=(255,255,255),stroke_width=1,stroke_fill=(0,0,0))
    for g in range(int(box[1]//10*10),int(box[3]),10):
        Y=(g-box[1])*Z
        d.line([(0,Y),(6,Y)],fill=(255,255,255));d.text((2,Y+1),str(g),fill=(255,255,255),stroke_width=1,stroke_fill=(0,0,0))
    return I
def sheet(boxes,out,cols,Z=8,**k):
    P=[panel(b,Z,**k) for b in boxes]
    W=max(p.width for p in P)+8;Hh=max(p.height for p in P)+8
    S=Image.new('RGB',(W*cols,Hh*((len(P)+cols-1)//cols)),(255,255,255))
    for i,p in enumerate(P):S.paste(p,(i%cols*W,i//cols*Hh))
    S.save(out)
def around(x,y,r=22):return (x-r,y-r,x+r,y+r)
if __name__=='__main__':
    sheet([around(*c) for c in[(706,912),(671,976),(605,1156),(726,1243),(756,956),(695,888),(696,983),(699,1050),(808,1129),(808,1159),(776,1194),(841,1085)]],'views/w1.png',4)
    sheet([around(*c) for c in[(1174,1277),(1222,1259),(1231,1220),(1430,1160),(1302,1281),(1264,976),(1303,970),(1320,974),(1386,998),(1404,1000),(1220,1042),(1470,1124)]],'views/e1.png',4)
    sheet([around(*c) for c in[(1234,1219),(1323,1224),(1225,1255),(1375,1055),(1284,1185),(1385,1168),(1310,990),(1164,1102),(1132,1198),(1244,1100),(1440,1222),(1406,1282)]],'views/e2.png',4)
