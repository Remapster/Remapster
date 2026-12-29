from lib import *
E=els()
D={a['id']:a for a in E}
for i in 'wall-570 wall-711 wall-712 wall-714 wall-571 wall-587 wall-507 wall-709 wall-558 wall-568 wall-548'.split():
    print(i,D[i]['d'][:900])
g=poly(D['floor-200']);f=[a for a in E if a['id'].startswith('floor')]
for i,a in D.items():
    if a['data-layer']!='walls' or 'trail' in a['class']: continue
    for p,c in a['subs']:
        if c or p[0]==p[-1]:
            w=shapely.Polygon(p)
            if not w.is_valid: w=w.buffer(0)
            pt=w.representative_point()
            for q in('floor-200','floor-100'):
                s=poly(D[q]).intersection(w).area/w.area
                if s>.15 and w.area<20000: print('closed line with floor inside',i,q,round(s,2),pt.wkt,round(w.area))
