from PIL import Image, ImageDraw
im=Image.open('views/view_680_980_yaw0_pitch-90_h2050.png').convert('RGB')
s=2.0176
g=Image.open('gamemap.webp').convert('RGB').resize((2048,2048))
x0,y0,x1,y1=410,700,960,1300
a=im.crop((int(850+(x0-680)*s),int(850+(y0-980)*s),int(850+(x1-680)*s),int(850+(y1-980)*s))).resize(((x1-x0)*3,(y1-y0)*3))
b=g.crop((x0,y0,x1,y1)).resize(a.size)
m=Image.blend(a,b,0.45)
for n,i in(('hg',m),('hv',a)):
    d=ImageDraw.Draw(i)
    for x in range(420,x1,20):
        d.line([((x-x0)*3,0),((x-x0)*3,i.height)],fill=(255,0,0) if x%100==0 else (120,160,255)); 
        d.text(((x-x0)*3+1,1),str(x),fill=(200,0,0))
    for y in range(700,y1,20):
        d.line([(0,(y-y0)*3),(i.width,(y-y0)*3)],fill=(255,0,0) if y%100==0 else (120,160,255)); d.text((1,(y-y0)*3+1),str(y),fill=(200,0,0))
    i.save(f'scratch/{n}.png')
