import numpy as np
from scipy import ndimage as nd
r=np.load('scratch/rng.npy'); X0,Y0=320,250
def scan(x0,x1,y0,y1):
    a=r[(y0-Y0)*4:(y1-Y0)*4,(x0-X0)*4:(x1-X0)*4]; m=a.max(0)   # tallest step met going straight across, per column
    q=m.reshape(-1,4).min(1); print([(x0+i,round(float(v),2)) for i,v in enumerate(q) if v<1.3])
scan(728,806,1616,1634)
