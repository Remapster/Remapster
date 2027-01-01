from PIL import Image
for n,y,xs in (("784-1088-880-1152",1120,(812,816,820,824,828,830,834,838,843,848)),("976-1344-1072-1408",1376,(1004,1008,1012,1016,1020,1023,1025,1026,1030,1035,1056))):
  X,Y=map(int,n.split("-")[:2])
  for m in("map","original"):
    im=Image.open(f"views/{m}-{n}-x8.png").convert("RGB")
    print(m,[(x,im.getpixel(((x-X)*8+2,(y-Y)*8+4))) for x in xs])
