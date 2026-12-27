from PIL import Image
import numpy as np, json
a=np.array(Image.open('heightmap.citadel.webp'))[:,:,0].astype(float)
for lo in (1,):
  h=-17.19+(a-1)*0.2282
def p(n,x0,y0,x1,y1):
  L=max(abs(x1-x0),abs(y1-y0)); o=[]
  for i in range(0,int(L)+1,2):
    x=x0+(x1-x0)*i/L; y=y0+(y1-y0)*i/L
    o.append(f"{(x if x1!=x0 else y):.0f}:{h[int(y*2),int(x*2)]:.1f}")
  print(n,' '.join(o))
p('north s',1008,740.5,1112,740.5); p('north n',1008,731.5,1176,731.5); p('north e s',1126,740.5,1178,740.5)
p('up',1179.5,640,1179.5,732)
p('A',1006,800,1062,800);p('B',1056,794,1056,834)
p('mid',1115.5,742,1115.5,870);p('low n',1126,859.5,1180,859.5)
p('right',1188.5,806,1188.5,880);p('east',1192,795.5,1231,795.5)
p('G',1184,880,1184,934);p('F',1152,928,1184,928)
p('C',1056,1010,1056,1092);p('D',1120,1150,1120,1184);p('E',1084,1184,1120,1184)
p('nw',928,704,928,720);p('sw',800,1130,800,1170)
p('hall n',928,882,928,930);p('hall s',928,1060,928,1106)
