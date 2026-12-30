from f import *
np.set_printoptions(linewidth=250,precision=1,suppress=True)
for x0,y0,x1,y1 in ((1356,1045,1361,1050),(1319.5,1041,1324,1046),(1269.5,1164,1273,1168),(1260.5,1155,1265,1158),(1303,1164,1307,1168),(1266,1096,1270,1099.5),(1251,1127,1254,1131),(1346,1045.5,1352.5,1049.5),(1269.5,1154.5,1273,1160),(1355.5,1089,1359,1093)):
    r0,r1,c0,c1=[int(q*4) for q in (y0-o[1],y1-o[1],x0-o[0],x1-o[0])]
    print('box',x0,y0,x1,y1,'floors',[(n,) for n in TK if F[n].intersects(box(x0,y0,x1,y1))])
    m=shapely.contains_xy(tor,u,v); g=shapely.contains_xy(G,u,v)
    for r in range(r0,r1): print(' '.join(('   nan' if np.isnan(Z[r,c]) else f'{Z[r,c]:6.1f}')+('.' if m[r,c] else 'g' if g[r,c] else '#') for c in range(c0,c1)))
