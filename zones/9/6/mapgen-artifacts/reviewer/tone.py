from PIL import Image
im=Image.open('scratch/walk/map-820-820-1220-1220-x4.png').convert('RGB')
for n,ys,xs in(("G-8",(985,995,1003,1012),range(842,890,5)),("H-9",(1162,1168,1175,1185),range(970,1016,5)),("I-8 ref",(1070,),range(1100,1140,5))):
  for y in ys: print(n,y,[(x,'%02x%02x%02x'%im.getpixel(((x-820)*4,(y-820)*4))) for x in xs])
