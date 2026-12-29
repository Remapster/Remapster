from lib import *
G=[(1386,998),(1220,1042),(695,888),(696,983),(699,1050),(808,1129),(808,1159),(776,1194),(1315,974),(1400,1000),(1429,1160),(1234,1219),(1323,1224),(1225,1255),(754,956),(1303,967)]
E=els();F=shapely.union_all([poly(a) for a in E if a['id'].startswith('floor')])
W={a['id']:shapely.union_all([shapely.LineString(p+([p[0]] if c else [])) for p,c in a['subs']]) for a in E if a['data-layer']=='walls'}
for g in G+[(1470,1124),(841,1085)]:
    p=shapely.Point(g);n=sorted((round(w.distance(p),1),i) for i,w in W.items())[:4]
    print(g,'on floor',F.contains(p),n)
b={a['id']:a for a in els('scratch/before.svg')};c={a['id']:a for a in E}
print([i for i in c if i not in b or b[i]['d']!=c[i]['d']],[i for i in b if i not in c])
