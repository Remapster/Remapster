import numpy as np
from PIL import Image,ImageDraw
z=np.load('scratch/m.npz'); w=np.load('scratch/w.npy'); acc,t,r=z['acc'],z['t'],z['r']
W=Image.new('RGB',(4*330,4*340))
for i,(x,y) in enumerate([(716,846),(752,912),(656,948),(1244,978),(1268,1008),(1328,1008),(656,1032),(716,1068),(1436,1068),(812,1152),(1424,1200),(1292,1212),(1328,1260),(1364,1296)]):
    R=20; sl=np.s_[int((y-R-760)*4):int((y+R-760)*4),int((x-R-540)*4):int((x+R-540)*4)]
    c=np.full((160,160,3),120,np.uint8); a,W_,rr=acc[sl],w[sl],r[sl]
    c[a&W_]=(150,200,150); c[a&~W_]=(230,160,60); c[~a&W_&(rr<2)]=(60,90,230); c[~a&~W_&(rr<2)]=(160,60,160); c[t[sl]]=(200,0,0)
    im=Image.fromarray(c).resize((320,320),0); W.paste(im,(i%4*330,i//4*340+12)); ImageDraw.Draw(W).text((i%4*330,i//4*340),f'{x-R}-{x+R},{y-R}-{y+R}',fill='white')
W.save('scratch/cs.png')
