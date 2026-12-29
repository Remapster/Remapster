import numpy as np,sys
z=np.load('scratch/m.npz');h=z['h'];al=z['al']
for a in sys.argv[1:]:
    x,y=map(float,a.split(','))
    print('---',a)
    for yy in np.arange(y-9,y+9.1,1.5): print(int(yy),' '.join('%5.1f'%h[int((yy-760)*4),int((xx-540)*4)] if al[int((yy-760)*4),int((xx-540)*4)] else '  ***' for xx in np.arange(x-10,x+10.1,1.5)))
