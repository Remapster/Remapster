exec(open('scratch/gaps.py').read().split("tru=w&(s<50)")[0])
import os
E=(T<1.9)&fin&w&(s<52)&~((X>1249)&(X<1377)&(Y>1025)&(Y<1181))&~((X>880)&(X<1090))
ld,n=nd.label(dr);z=np.bincount(ld.ravel());z[0]=0;main=z.argmax();dt=nd.distance_transform_edt(E|dr)
ways=[]
for i in np.argsort(-z):
    if z[i]<20*k*k: break
    p=np.argwhere(ld==i);c=o+p.mean(0)[::-1]/k
    if i==main or 800<c[0]<1115 and c[1]<1280 and not (c[0]<835): continue
    if 1246<c[0]<1382 and 1022<c[1]<1184: continue
    y0,x0=np.maximum(p.min(0)-120,0);y1,x1=p.max(0)+120;S=(slice(y0,y1),slice(x0,x1))
    m=(E|dr)[S];ids=np.arange(m.size).reshape(m.shape);R=[];C=[];L=[];q_=dr[S];D0=dt[S]
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
        A=(slice(0,m.shape[0]-dy),slice(max(0,-dx),m.shape[1]-max(0,dx)));Q=(slice(dy,None),slice(max(0,dx),m.shape[1]-max(0,-dx)))
        g_=m[A]&m[Q];R.append(ids[A][g_]);C.append(ids[Q][g_]);L.append(np.hypot(dy,dx)*np.where(q_[A][g_]&q_[Q][g_],.05,1+4/D0[A][g_]))
    G=coo_matrix((np.concatenate(L),(np.concatenate(R),np.concatenate(C))),shape=(m.size,)*2).tocsr()
    D_,P_=dijkstra(G,False,ids[tuple(p[0]-[y0,x0])],return_predecessors=True)
    tg=ids[(ld[S]==main)];j=tg[np.argmin(D_[tg])]
    if not np.isfinite(D_[j]): print('SEALED in the data',c.round(),int(z[i][path]));continue
    r=[j]
    while P_[r[-1]]>=0:r.append(P_[r[-1]])
    pts=[(a//m.shape[1],a%m.shape[1]) for a in r];out=[q for q in pts if not q_[q]]
    ln=[(float(o[0]+(x0+x+.5)/k),float(o[1]+(y0+y+.5)/k)) for y,x in pts if not q_[y,x]]
    L_=LineString(ln).simplify(.7) if len(ln)>1 else None;w_=min(D0[q] for q in out)*2/k if out else 0
    print([tuple(np.round(o+np.array([x0+x,y0+y])/k,1)) for y,x in out[:3]] if out else (lambda t:[tuple(np.round(o+np.array([x0+t[1],y0+t[0]])/k,1))])(next(a for a,b in zip(pts,pts[1:]) if ld[S][a]!=ld[S][b])));print('way in',c.round(),int(z[i][path]),'narrowest',round(w_,1),'px, long',round(L_.length,1) if L_ else 0,[tuple(np.round(a)) for a in (L_.coords[0],L_.coords[-1])] if L_ else '')
    if L_ and w_>=.6 and L_.length<40: ways.append([list(a) for a in L_.coords])

