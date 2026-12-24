import numpy as np, json
from PIL import Image
from scipy.optimize import least_squares
from scipy.ndimage import map_coordinates, gaussian_filter
g=np.array(Image.open('gamemap.webp').convert('L')).astype(float); print(g.shape)
g=gaussian_filter(g,.6)
def samp(x,y): # map px -> gamemap (data shift +1,-1)
    s=2048/g.shape[0]; return map_coordinates(g,[(np.array(y)+1)/s-.5,(np.array(x)-1)/s-.5],order=1,mode='nearest')
def circ(P):
    P=np.array(P,float)
    f=lambda c:np.hypot(P[:,0]-c[0],P[:,1]-c[1])-c[2]
    return least_squares(f,[P[:,0].mean(),P[:,1].mean(),300]).x
def refine(name,P,a0,a1,it=4):
    c=circ(P);print(name,'init',c.round(1))
    for k in range(it):
        w=[14,9,6,5][k];Q=[]
        for a in np.radians(np.arange(a0,a1,1.5)):
            r=np.arange(c[2]-w,c[2]+w,.5);x=c[0]+r*np.cos(a);y=c[1]+r*np.sin(a);v=samp(x,y)
            i=v.argmin()
            if np.median(v)-v[i]>6:Q.append((x[i],y[i]))
        Q=np.array(Q)
        f=lambda c:np.hypot(Q[:,0]-c[0],Q[:,1]-c[1])-c[2]
        c=least_squares(f,c,loss='soft_l1').x
    print(name,'fit',c.round(1),len(Q),'resid',np.abs(np.hypot(Q[:,0]-c[0],Q[:,1]-c[1])-c[2]).mean().round(2))
    print('  ends',Q[0].round(),Q[-1].round())
refine('west',[(465,705),(576,786),(618,845),(660,1024),(640,1135),(465,1333)],-60,60)
refine('outN',[(618,843),(690,833),(740,842),(790,871),(830,920),(862,975)],-110,-15)
refine('inN',[(635,876),(690,867),(745,886),(790,925),(820,965)],-105,-20)
refine('outS',[(622,1200),(690,1207),(740,1198),(790,1170)],40,105)
refine('inS',[(635,1172),(690,1178),(745,1160),(790,1125),(822,1085)],20,105)
refine('se',[(776,1190),(740,1270),(700,1330),(600,1430),(445,1505)],5,70)
W=json.load(open('walkable.geojson'))
from shapely.geometry import shape,Point
for x,y in[(952,890),(988,890),(952,854),(970,854),(985,1160),(955,1158),(950,847),(736,1024),(730,1024)]:
    print((x,y),[{k:v for k,v in f['properties'].items() if k in('id','level','room','reached','piece','reachable','h')} for f in W['features'] if shape(f['geometry']).contains(Point(x,y))])
print(W['features'][0]['properties'])
