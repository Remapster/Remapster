import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/prof.py').read())
# step: height 1.0px outside the reach edge minus 1.0px inside; 
i=lambda t:int(t*2)+24
for o,n in((-1,1),(-1.5,1.5),(-.5,1.5),(-2,3)):
    d=pr[:,i(o)]-pr[:,i(n)]
    print(o,n,np.round(np.nanpercentile(d,[2,5,10,25,50,75,90]),2),'run yalm',(n-o)*1.25)
nan=np.isnan(pr).mean(0);print('nodata share',dict(zip(np.arange(-12,6.5,.5),nan.round(2))))
# sub-px profile at some samples
for x0,y0,x1,y1 in((760,1436,760,1462),(704,1440,704,1466),(1055,1030,1082,1030),(1505,1218,1534,1218),(744,684,714,684),(800,690,770,690)):
    print((x0,y0,x1,y1),[ (round(float(t*np.hypot(x1-x0,y1-y0)),1),round(float(h(x0+(x1-x0)*t,y0+(y1-y0)*t)),1)) for t in np.linspace(0,1,54)])
