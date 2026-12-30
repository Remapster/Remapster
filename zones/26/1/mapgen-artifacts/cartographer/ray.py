from math import *
def hit(ex,ey,yaw,pitch,px,py,h=1.5):
    y,p=radians(yaw),radians(pitch); a=(px-512)/512; b=(384-py)/512
    f=cos(p)-b*sin(p); z=sin(p)+b*cos(p); t=-h/z*3.2
    return round(ex+t*(f*sin(y)+a*cos(y)),1),round(ey+t*(-f*cos(y)+a*sin(y)),1)
print('ps SE',hit(1335,1165,325,-10,512,480),'SW',hit(1335,1165,325,-10,285,430),'E-far',hit(1335,1165,325,-10,716,368))
for q in((125,423),(608,421),(690,418),(785,414),(815,402)):print('pe',q,hit(1345,1142,270,-10,*q))
for q in((333,350),(410,420),(540,395),(655,380)):print('pn',q,hit(1332,1115,205,-10,*q))
