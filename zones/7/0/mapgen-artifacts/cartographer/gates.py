exec(open('scratch/gaps.py').read().split("tru=w&(s<50)")[0])
import sys
E=(T<1.7)&fin&w&(s<50)
E&=~((X>1249)&(X<1377)&(Y>1025)&(Y<1181))
# keep only the plains
E&=shapely.contains_xy(shapely.union_all(fl[-1:]) if 0 else shapely.box(556,770,1530,1340),X,Y)&~((X>835)&(X<1090)&(Y<1255))
dt=nd.distance_transform_edt(E)/k
band=E&~dr;lb,n=nd.label(band,np.ones((3,3)));rows=[]
def route(m,a,bs):
    ids=np.arange(m.size).reshape(m.shape);R=[];C=[];L=[]
    dd=dtl
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
        A=(slice(0,m.shape[0]-dy),slice(max(0,-dx),m.shape[1]-max(0,dx)));Q=(slice(dy,None),slice(max(0,dx),m.shape[1]-max(0,-dx)))
        q=m[A]&m[Q];R.append(ids[A][q]);C.append(ids[Q][q]);L.append(np.hypot(dy,dx)*(1+6/(dd[A][q]+dd[Q][q]+.1)))
    G=coo_matrix((np.concatenate(L),(np.concatenate(R),np.concatenate(C))),shape=(m.size,)*2).tocsr()
    D_,P_=dijkstra(G,False,ids[tuple(a)],return_predecessors=True);b=bs[np.argmin(D_[ids[bs[:,0],bs[:,1]]])];i=ids[tuple(b)]
    if not np.isfinite(D_[i]): return None
    r=[i]
    while r[-1]!=ids[tuple(a)]:r.append(P_[r[-1]])
    return [(i//m.shape[1],i%m.shape[1]) for i in r]
for i,sl in enumerate(nd.find_objects(lb),1):
    sl=tuple(slice(max(0,q.start-2),q.stop+2) for q in sl);me=lb[sl]==i
    if me.sum()<8: continue
    l,m=nd.label(nd.binary_dilation(me,np.ones((3,3)))&dr[sl],np.ones((3,3)))
    if m<2: continue
    p=160;y0,y1=max(0,sl[0].start-p),sl[0].stop+p;x0,x1=max(0,sl[1].start-p),sl[1].stop+p
    sub=dr[y0:y1,x0:x1];cs=[np.argwhere(l==j) for j in range(1,m+1)];cs=[c for c in cs if len(c)>=2]
    # group the sides: those near one another by a drawn way are one side
    grp=[]
    for c in cs:
        for G_ in grp:
            if G_[1][tuple(c[0]+[sl[0].start-y0,sl[1].start-x0])]<30*k: G_[0].append(c);break
        else: grp.append(([c],far(sub,c[0]+[sl[0].start-y0,sl[1].start-x0])))
    if len(grp)<2: continue
    allow=me|(l>0);dtl=dt[sl]
    for g2 in grp[1:]:
        bs=np.vstack(g2[0]);best=None
        for g1 in grp:
            if g1 is g2: break
            r=route(allow,g1[0][0][len(g1[0][0])//2],bs)
            if r:
                wd=min(dtl[q] for q in r)*2
                if best is None or wd>best[0]: best=(wd,r,g1[1][tuple(bs[0]+[sl[0].start-y0,sl[1].start-x0])]/k)
        if best:
            L=LineString([(o[0]+(sl[1].start+x+.5)/k,o[1]+(sl[0].start+y+.5)/k) for y,x in best[1]]).simplify(.8)
            rows.append((round(best[0],1),round(L.length,1),float(np.round(best[2],0)),[[round(a,1),round(b,1)] for a,b in L.coords]))
rows.sort(key=lambda r:-r[0]);print(len(rows))
for r in rows: print('width',r[0],'long',r[1],'detour',r[2],r[3][:1],r[3][-1:],len(r[3]))
json.dump(rows,open('scratch/gates.json','w'))
