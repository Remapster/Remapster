import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
def rt(cost,a,b):
    H,W=cost.shape; ids=np.arange(H*W).reshape(H,W); A=[];B=[];C=[]
    for p,q in ((np.s_[:,:-1],np.s_[:,1:]),(np.s_[:-1],np.s_[1:]),(np.s_[:-1,:-1],np.s_[1:,1:]),(np.s_[:-1,1:],np.s_[1:,:-1])):
        A.append(ids[p].ravel());B.append(ids[q].ravel());C.append(((cost[p]+cost[q])/2).ravel())
    G=coo_matrix((np.concatenate(C),(np.concatenate(A),np.concatenate(B))),shape=(H*W,)*2).tocsr()
    _,pr=dijkstra(G,directed=False,indices=ids[a],return_predecessors=True)
    x=ids[b];out=[]
    while x>=0: out.append(divmod(int(x),W)); x=pr[x]
    return out[::-1],0
