from PIL import Image
im=Image.open('scratch/drops.png'); ox,oy=479,573
spots=[(538,1180),(674,742),(934,793),(1016,952),(643,1030),(549,625),(617,696),(762,680),(1185,955),(658,1255),(640,960),(700,1120)]
for x,y in spots:
    c=im.crop((x-ox-6,y-oy-6,x-ox+6,y-oy+6)); d=list(c.getdata()); print((x,y),'max',max(d),'mean',round(sum(d)/len(d)))
Image.eval(im,lambda v:min(255,v*2)).save('scratch/drops-x2.png')
