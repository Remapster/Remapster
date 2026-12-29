import numpy as np, json
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from scipy import ndimage as nd
im=np.array(Image.open('heightmap.field.webp').convert('RGBA'))
print(im.shape, im[1150*4,1520*4], im[1150*4,800*4])
h=im[...,0].astype(float)*0.4118-12.03; a=im[...,3]>128
def reg(x0,y0,x1,y1,sx,sy,name,maxs):
    H=h[y0*4:y1*4,x0*4:x1*4]; A=a[y0*4:y1*4,x0*4:x1*4]
    # smooth over quantising
    w=nd.gaussian_filter(A.astype(float),3); G=nd.gaussian_filter(np.where(A,H,0),3)/np.maximum(w,1e-3)
    gy,gx=np.gradient(G); s=np.hypot(gx,gy)*3.2
    m=A&(s<maxs); m=nd.binary_opening(m,iterations=3)
    l,n=nd.label(m); k=l[(sy-y0)*4,(sx-x0)*4]; r=nd.binary_closing(np.pad(l==k,20),iterations=8)[20:-20,20:-20]
    out=np.zeros(H.shape+(3,),np.uint8); v=np.clip((G-np.percentile(H[A],2))/(np.percentile(H[A],98)-np.percentile(H[A],2)),0,1)*200+40
    out[...]=np.where(A,v,0)[...,None]; out[r,1]=255
    im2=Image.fromarray(out).resize((out.shape[1]*3//2,out.shape[0]*3//2)); 
    from PIL import ImageDraw
    d=ImageDraw.Draw(im2)
    for x in range(x0-x0%20+20,x1,20): d.line([((x-x0)*6,0),((x-x0)*6,im2.size[1])],fill=(255,80,80)); d.text(((x-x0)*6,0),str(x),fill=(255,255,0))
    for y in range(y0-y0%20+20,y1,20): d.line([(0,(y-y0)*6),(im2.size[0],(y-y0)*6)],fill=(255,80,80)); d.text((0,(y-y0)*6),str(y),fill=(255,255,0))
    im2.save(f'scratch/{name}.png')
reg(580,1055,745,1175,650,1105,'west',0.95)
reg(1480,1030,1670,1200,1545,1140,'east',0.95)
