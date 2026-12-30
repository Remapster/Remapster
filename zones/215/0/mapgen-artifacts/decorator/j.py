from f import *
for nm,(x0,y0,x1,y1) in dict(f407=(1295,1032,1302,1037),f302=(1254.5,1137,1258.5,1141.5),f304=(1322,1173,1328,1177),f433=(1332,1177,1339,1181),up1=(1368.5,1093,1373.5,1099),up2=(1364.5,1104.5,1369.5,1109.5)).items():
    r0,r1,c0,c1=[int(q*4) for q in (y0-o[1],y1-o[1],x0-o[0],x1-o[0])]
    m=shapely.contains_xy(tor,u,v); g=shapely.contains_xy(G,u,v)
    print(nm,x0,y0)
    for r in range(r0,r1): print(' '.join(('  nan' if np.isnan(Z[r,c]) else f'{Z[r,c]:5.1f}')+('.' if m[r,c] else 'g' if g[r,c] else '#') for c in range(c0,c1)))
