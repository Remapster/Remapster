import numpy as np
from PIL import Image
S={t:np.array(Image.open(f'heightmap.{t}.webp')) for t in('street','lower')}
def prof(t,x0,y0,x1,y1,n=None):
    n=n or int(max(abs(x1-x0),abs(y1-y0)))+1
    out=[]
    for i in range(n):
        x=round(x0+(x1-x0)*i/(n-1));y=round(y0+(y1-y0)*i/(n-1));p=S[t][y,x]
        out.append('--' if p[3]==0 else f'{int(p[0])*.1655-19.95:.1f}')
    print(t,(x0,y0,x1,y1),' '.join(out))
prof('street',960,930,960,948)
prof('street',966,952,1015,952)
prof('street',966,972,1015,972)
prof('lower',969,812,969,842)
prof('lower',1021,812,1021,842)
prof('lower',969,1206,969,1236)
prof('street',926,675,926,705)
prof('lower',995,782,995,806)
prof('street',1060,999,1130,999)
prof('street',1066,1049,1150,1049)
prof('street',650,1024,725,1024)
prof('street',775,995,790,995)
prof('street',736,985,736,1000)
prof('street',736,1045,736,1070)
prof('street',655,765,672,790)
prof('street',726,1024,746,1024)
prof('street',1000,1097,966,1097)
prof('street',1068,1345,1068,1375)
