import sys;sys.path.insert(0,'scratch')
from base import *
h=np.load('scratch/h.npy')
def test(name,a,b,box):
    x0,y0,x1,y1=box;s=h[y0*4:y1*4,x0*4:x1*4];s=np.where(np.isnan(s),999,s)
    for sg in (1,3):
        g=nd.gaussian_filter(s,sg);gy,gx=np.gradient(g);sl=np.degrees(np.arctan(np.hypot(gx,gy)*3.2))
        for t in range(20,80,2):
            l,n=nd.label(sl<t);i=l[(a[1]-y0)*4,(a[0]-x0)*4];j=l[(b[1]-y0)*4,(b[0]-x0)*4]
            if i and i==j:
                t0=t-2;l0,_=nd.label(sl<t0);m=(l==i)&~(sl<t0);
                ys,xs=np.where(m);print(name,'sigma',sg,'joins at',t,'deg');break
test('SE basin',(1150,1400),(1165,1460),(1080,1350,1210,1510))
test('SE W',(1120,1440),(1165,1460),(1130-20,1426,1210,1510))
test('spring',(790,570),(790,545),(750,500,815,590))
test('low basin',(850,600),(860,650),(822,590,880,690))
test('shelf',(803,700),(835,700),(790,690,850,712))
test('SW',(570,1500),(620,1520),(566,1488,650,1550))
test('SWpit',(610,1430),(600,1400),(566,1390,620,1450))
test('SW E',(660,1440),(705,1440),(650,1400,715,1480))
test('lake S',(830,1540),(810,1490),(780,1480,850,1550))
