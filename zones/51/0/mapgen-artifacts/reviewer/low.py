import sys; sys.path[:0]=['.','scratch']
import numpy as np, steep
# for each wall: points where the largest rise over 0.8 px (1 yalm) across it is lowest
for w in ['wall-127','wall-160','wall-260','wall-7','wall-177','wall-100','wall-97','wall-158','wall-261','wall-135','wall-94','wall-34','wall-71','wall-6','wall-9','wall-237','wall-91','wall-205']:
    p=[(st,tuple(c.round().astype(int))) for c,st,_ in steep.R[w] if st==st]
    p.sort(key=lambda t:t[0]); print(w,len(p),[(round(a,1),(int(b[0]),int(b[1]))) for a,b in p[:4]], 'share under 1.4:',round(np.mean([a<1.4 for a,_ in p]),2) if p else None)
