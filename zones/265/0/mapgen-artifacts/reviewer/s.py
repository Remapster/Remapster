from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
# lower side sampled 3..40 px from ledges, horizontal
for n,x,y,d in [('canyon W ledge-11 y1240',1165,1240,1),('canyon E t13479 y1240',1188,1240,-1),('canyon y1400 W',1166,1400,1),('ledge-5 strip y930',813,930,1),('ledge-7 strip y930',845,930,1),('t0dbb3 y960',876,960,1),('ledge-13 y800',1156,800,-1),('ledge t13479 y1120',1155,1120,-1)]:
  print(n,[sum(im.getpixel((x+d*k-64,y-64)))//3 for k in (0,2,4,6,8,10,14,18,24,30,40)])
