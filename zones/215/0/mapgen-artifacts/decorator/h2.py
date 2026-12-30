import sys; sys.path.insert(0,'scratch'); sys.path.insert(0,'.')
from geo import *
import numpy as np, shapely, measure, json
D=paths('drawing.svg'); C=paths('decor.svg')
F={k:poly(v[1]) for k,v in D.items() if k.startswith('floor-')}
TK=[k for k in F if D[k][0]=='parradamo-tor']
tor=unary_union([F[k] for k in TK]); G=F['floor-200']
Z,k,o=measure.heights('land',1240,1016,1392,1192)
u,v=np.meshgrid(o[0]+(np.arange(Z.shape[1])+.5)/k,o[1]+(np.arange(Z.shape[0])+.5)/k)
