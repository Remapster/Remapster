from ws import *
from ways import LAND
mk=np.zeros(ok.shape,np.int16)
land=(dG>9)&(dR>20)&ok&(T>.25); 
yy,xx=np.mgrid[0:ok.shape[0],0:ok.shape[1]]
for x,y in LAND: land|=np.hypot(xx-(x-X0)*2,yy-(y-Y0)*2)<8
land&=~nd.binary_dilation(rt,iterations=6)
mk[land]=2; mk[~ok]=3; mk[rt|(nd.binary_erosion(G,iterations=14)&(dG==0)&(dR<18)&(s<.5)&~land)]=1
bk=np.clip((nd.gaussian_filter(np.where(ok,np.minimum(s,1.5),0),.7)-.35)/.6,0,1)
E=(bk*200+T*45).astype(np.uint8)
w=nd.watershed_ift(E,mk); way=(w==1)&ok
way=nd.binary_opening(way,iterations=2); lab,n=nd.label(way); sz=np.bincount(lab.ravel()); sz[0]=0; way=np.isin(lab,np.where(sz>1200)[0]); way=nd.binary_fill_holes(way)&(ok|~nd.binary_opening(~ok,iterations=6))
np.save('scratch/way.npy',way)
im=np.zeros((*ok.shape,3),np.uint8)+30; v=(T*110+50).astype(np.uint8); im[...,1]=v; im[...,0]=v//2; im[...,2]=v//2; im[~ok]=(30,30,40)
im[way]=im[way]//2+np.array([130,100,30],np.uint8); im[(s>.8)&ok]=(255,40,40); im[rt]=(255,255,255); im[land]=im[land]//2+np.array([0,0,70],np.uint8)
im=Image.fromarray(im); dr=ImageDraw.Draw(im)
for x in range(350,1760,50): [dr.text(((x-X0)*2+1,y),str(x),fill=(0,255,255)) for y in (2,700,1400,2100)]; dr.line([((x-X0)*2,0),((x-X0)*2,2816)],fill=(60,60,130))
for y in range(500,1888,50): [dr.text((x,(y-Y0)*2),str(y),fill=(0,255,255)) for x in (2,700,1400,2100)]; dr.line([(0,(y-Y0)*2),(2880,(y-Y0)*2)],fill=(60,60,130))
im.save('scratch/w.png'); im.crop((0,0,1440,1440)).save('scratch/w_NW.png'); im.crop((1280,400,2780,1560)).save('scratch/w_NE.png'); im.crop((150,1240,1450,2660)).save('scratch/w_SW.png'); im.crop((1080,1160,2240,2650)).save('scratch/w_SE.png')
