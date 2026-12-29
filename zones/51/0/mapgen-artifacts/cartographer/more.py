import sys; sys.path[:0]=['scratch']
from mm import *
from PIL import Image, ImageDraw
w=np.repeat(np.repeat(np.load('scratch/way1.npy'),2,0),2,1)
for lim in (.35,.5,.65):
    fr=(b<.85)&(T<lim); fr=nd.binary_erosion(fr,iterations=1)
    lab,n=nd.label(fr|w); f=np.isin(lab,np.unique(lab[w]))&~w; f=nd.binary_opening(f,iterations=4)
    l,n=nd.label(f); sz=np.bincount(l.ravel()); 
    print(lim,[(int(sz[i]/4),tuple(int(v) for v in (nd.center_of_mass(l==i)[1]/2+X0,nd.center_of_mass(l==i)[0]/2+Y0))) for i in np.argsort(-sz) if i and sz[i]/4>150][:40])
    if lim==.5: F5=f
im=np.zeros((*b.shape,3),np.uint8)+30; v=(T*150+50).astype(np.uint8); im[...,1]=v; im[...,0]=v//2; im[...,2]=v//2; im[w]=(150,120,50); im[F5]=(230,80,230); im[(b>.85)&(b<9)]=(255,40,40)
im=Image.fromarray(im[:,:]); dr=ImageDraw.Draw(im)
for x in range(400,1760,100): [dr.text(((x-X0)*2+1,y),str(x),fill=(0,255,255)) for y in (2,700,1400,2100)]; dr.line([((x-X0)*2,0),((x-X0)*2,2816)],fill=(60,60,130))
for y in range(500,1888,100): [dr.text((x,(y-Y0)*2),str(y),fill=(0,255,255)) for x in (2,700,1400,2100)]; dr.line([(0,(y-Y0)*2),(2880,(y-Y0)*2)],fill=(60,60,130))
im.save('scratch/more.png')
# lowest bank between hollow and southwest clearing
for x in range(700,745,3):
    q=s[(1636-480)*4:(1672-480)*4,(x-320)*4]; hh=h[(1636-480)*4:(1672-480)*4,(x-320)*4]; i=int(np.argmax(q)); print(x,'steepest',round(float(q[i]),2),'at y',1636+i/4,'rise over 1.5 yalm',round(float(np.nanmax(np.abs(hh[5:]-hh[:-5]))),1),end=' | ')
