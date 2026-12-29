import sys
from PIL import Image,ImageDraw,ImageEnhance
def crop(x0,y0,x1,y1,z,out,lines=()):
    im=Image.open('gamemap.webp').convert('RGB').crop((x0//4,y0//4,x1//4,y1//4)).resize(((x1-x0)*z,(y1-y0)*z),3)
    im=ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.1)).enhance(1.7); d=ImageDraw.Draw(im)
    for x in range((x0+19)//20*20,x1,20):
        d.line([((x-x0)*z,0),((x-x0)*z,(y1-y0)*z)],fill=(90,90,255) if x%100==0 else (170,170,220),width=1); d.text(((x-x0)*z+2,2),str(x),fill=(0,0,200))
    for y in range((y0+19)//20*20,y1,20):
        d.line([(0,(y-y0)*z),((x1-x0)*z,(y-y0)*z)],fill=(90,90,255) if y%100==0 else (170,170,220),width=1); d.text((2,(y-y0)*z+2),str(y),fill=(0,0,200))
    for p,c in lines: d.line([((x-x0)*z,(y-y0)*z) for x,y in p],fill=c,width=2)
    im.save(out)
if __name__=='__main__':
    import pickle; el=pickle.load(open('scratch/river.pkl','rb'))[1]
    L=[(p.exterior.coords,(0,0,200)) for p in el.geoms]
    crop(870,464,1220,844,4,'views/g1.png',L)
    crop(940,800,1300,1160,4,'views/g2.png',L)
    crop(1240,840,1540,1240,4,'views/g3.png',L)
    crop(1240,1200,1600,1600,4,'views/g4.png',L)
    crop(900,1080,1360,1400,3,'views/g5.png',L)
