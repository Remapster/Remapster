import sys; sys.path.insert(0,'scratch')
from bars import *
F=floor(); L=F.boundary
e=E[6]
for X in range(1026,1038):
  for Y in (1101,1102):
    f=(e[0],X,Y)+e[3:]; u=unary_union(place(f)); print(X,Y,round(u.intersection(F).area,1),'line overlap',round(u.intersection(L.buffer(1.5)).area))
