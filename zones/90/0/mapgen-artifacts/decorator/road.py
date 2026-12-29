from shapely.geometry import LineString
c=LineString([(1073,561),(1074,553),(1072,541),(1074,534),(1080,529),(1091,528),(1098,531),(1103,537),(1104,552),(1107,564),(1104,574),(1105,584),(1110,590),(1116,592),(1127,591),(1135,589)])
p=c.buffer(4,quad_segs=2).simplify(.5)
q=[]
for x,y in p.exterior.coords[:-1]:
    t=(round(x),round(y))
    if not q or q[-1]!=t:q.append(t)
print('M'+' L'.join('%d,%d'%t for t in q)+' Z')
