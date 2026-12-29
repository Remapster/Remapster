from PIL import Image
import numpy as np
im=np.array(Image.open('views/cave-cover-185-175-140.png').convert('RGB')).astype(int)
c=lambda r,g,b:(abs(im-np.array([r,g,b])).sum(2)<60)
cy=c(64,208,232); gr=c(40,200,72)
print(im[205,615],'cyan mu2',cy.sum()/100,'green',gr.sum()/100)
# widest cyan: survive erosion of n px
m=cy.copy()
for n in range(1,12):
    m=m[1:-1,1:-1]&m[:-2,1:-1]&m[2:,1:-1]&m[1:-1,:-2]&m[1:-1,2:]; m=np.pad(m,1)
    ys,xs=np.nonzero(m); print(n,len(xs),[(185+(x-34)/10,175+(y-34)/10) for x,y in list(zip(xs,ys))[:4]])
