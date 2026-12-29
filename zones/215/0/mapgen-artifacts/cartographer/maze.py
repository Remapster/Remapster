from lib import *
E=els()
for name,B,fid in(('west',(555,780,910,1265),'floor-100'),('east',(1075,880,1500,1325),'floor-200')):
    F=poly([a for a in E if a['id']==fid][0]);D=rast(F,B)
    h=H('L0',B);M=np.isfinite(h)
    # flat-ish ground of the plain: component by step
    lab=measure.floors(h,1.0);c=np.bincount(lab[lab>=0]);big=c.argmax()
    A=lab==big
    print(name,'data',M.sum()/16,'drawn',D.sum()/16,'main comp',A.sum()/16,'main not drawn',(A&~D).sum()/16,'drawn not data',(D&~M).sum()/16,'other comps',np.sort(c)[::-1][1:8]/16)
    im=np.zeros(M.shape+(3,),np.uint8)+90
    im[M]=(200,160,90);im[A&D]=(120,190,120);im[A&~D]=(230,30,30);im[M&~A&D]=(255,0,255);im[~M&D]=(40,80,255)
    Image.fromarray(im).save(f'views/maze-{name}.png')
    np.savez(f'scratch/{name}.npz',D=D,h=h,lab=lab,A=A)
