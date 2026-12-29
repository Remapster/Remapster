from PIL import Image,ImageDraw
P=[('956,790',-10),('828,918',-20),('892,854',-10),('1212,854',-20),('1244,1024',-20),('1148,1258',-30),('978,1216',-20)]
W=Image.new('RGB',(2000,1000))
for i,(p,h) in enumerate(P):
    im=Image.open(f'views/m-{p}.png').convert('RGB').point(lambda v:min(255,int((v/255)**.6*255)))
    x,y=map(int,p.split(','));s=2*(60-h)*1.6/1024
    r=50/s; c=im.crop((int(512-r),int(384-r),int(512+r),int(384+r))).resize((490,490))
    d=ImageDraw.Draw(c)
    for k in range(-50,51,10):
        q=(k+50)*4.9
        d.line((q,0,q,490),fill=(90,160,90));d.line((0,q,490,q),fill=(90,160,90))
        d.text((q,2),str(x+k),fill='red');d.text((2,q),str(y+k),fill='red')
    W.paste(c,((i%4)*500,(i//4)*500))
W.save('views/mouths.png')
