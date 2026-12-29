from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in [('low middle',1050,1010),('low middle2',900,1010),('low by ledge n',1145,1140),('low NE way',1140,800),('canyon',1175,1230),('canyon2',1190,1285),('canyon3',1160,1318),('canyon foot w',1170,1240),('canyon foot e',1183,1240),('canyon s',1195,1400),('plateau15 w',1100,1270),('plateau15 e',1225,1260),('plateau15 e2',1230,1000)]:
  p=[im.getpixel((x-64+i,y-64+j)) for i in range(-2,3) for j in range(-2,3)]
  print(n,(x,y),tuple(sum(c)//25 for c in zip(*p)))
