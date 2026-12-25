from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in [("entry 21y",925,1405),("entry 16y",955,1373),("chamber 11y",985,1370),("south hall 0",1025,1175),("southeast hall 0",1205,1130),("north hall -5",1035,650),("great hall -5",905,850),("east hall -9",1100,945),("middle cave -9",1025,1010),("NE cave -14",1215,710),("crossing -15",1190,797),("paper",400,400)]:
    p=[im.getpixel((x-64+i,y-64+j)) for i in(-1,0,1) for j in(-1,0,1)]
    print(n,[sum(c[k] for c in p)//9 for k in range(3)])
