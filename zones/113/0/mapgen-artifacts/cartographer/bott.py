import numpy as np
from scipy import ndimage as ni
H=np.load('scratch/H.npy');Hf=np.where(np.isnan(H),99,H)
def P(x,y): return (int((y-540)*4),int((x-736)*4))
for sg in (0.7,1.2):
  G=ni.gaussian_gradient_magnitude(Hf,sg)/(1.25/4)
  for n,a,b,box in (('L3',(1120,765),(1118,790),(1104,755,1138,800)),('L6',(1090,930),(1090,955),(1070,925,1108,958)),('L5',(1090,955),(1080,990),(1070,950,1108,995)),
     ('L1',(990,890),(990,920),(940,780,1060,930)),('L2',(900,1000),(950,1000),(880,975,1000,1130)),('L4',(1150,840),(1150,875),(1100,800,1170,905))):
    x0,y0,x1,y1=box; sl=np.s_[(y0-540)*4:(y1-540)*4,(x0-736)*4:(x1-736)*4]; g=G[sl]
    pa=(P(*a)[0]-(y0-540)*4,P(*a)[1]-(x0-736)*4); pb=(P(*b)[0]-(y0-540)*4,P(*b)[1]-(x0-736)*4)
    for t in np.arange(.2,4,.05):
      l,_=ni.label(g<t)
      if l[pa] and l[pa]==l[pb]:
        # crossing location: pixels newly allowed
        l2,_=ni.label(g<t-.05); A=l==l[pa]; new=A&(g>=t-.05)
        q=ni.binary_dilation(l2==l2[pa],iterations=2)&new if l2[pa] else new
        yy,xx=np.nonzero(q&ni.binary_dilation(l2==l2[pb],iterations=4)) if l2[pb] else ([],[])
        print(sg,n,'slope',round(t,2),round(np.degrees(np.arctan(t))),'deg', sorted({(x0+int(x)//4,y0+int(y)//4) for x,y in zip(xx,yy)})[:4]); break
