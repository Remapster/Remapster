exec(open('scratch/gaps.py').read().split("tru=w&(s<50)")[0])
from PIL import Image,ImageDraw
im=np.zeros(f.shape+(3,),'uint8');im[...]=(255,255,255)
im[T>1.2]=(205,230,205);im[T>1.7]=(255,215,120);im[T>2.5]=(225,140,60);im[T>3.5]=(150,70,30);im[~fin]=(60,60,70)
im[(T<=1.7)&fin&~w]=(255,150,200)
for nm,(x0,y0,x1,y1) in dict(w1=(570,820,780,1020),w2=(620,1000,860,1250),e1=(1210,930,1480,1070),e2=(1180,1040,1300,1290),e3=(1370,1060,1500,1290),e4=(1290,1180,1420,1310)).items():
    z=int(min(8,1500/max(x1-x0,y1-y0)));a=im[int((y0-o[1])*k):int((y1-o[1])*k),int((x0-o[0])*k):int((x1-o[0])*k)]
    p=Image.fromarray(a).resize(((x1-x0)*z,(y1-y0)*z),0);d=ImageDraw.Draw(p)
    for l in wl: d.line([((x-x0)*z,(y-y0)*z) for x,y in l.coords],fill=(0,0,255),width=2)
    for x in range(x0-x0%20+20,x1,20): d.line([((x-x0)*z,0),((x-x0)*z,8)],fill='red');d.text(((x-x0)*z+2,0),str(x),fill='red')
    for y in range(y0-y0%20+20,y1,20): d.line([(0,(y-y0)*z),(8,(y-y0)*z)],fill='red');d.text((2,(y-y0)*z+1),str(y),fill='red')
    p.save(f'scratch/ov_{nm}.png')
