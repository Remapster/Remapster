from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in [('north',1024,720),('sidetunnel',900,1112),('westloopW',705,1320),('westloopE',769,1300),('westend',606,1536),('eastend',1440,1408),('east',1280,1120),('chambW',842,1450),('H8',1060,1056)]:
    print(n,x,y,'#%02x%02x%02x'%im.getpixel((x-64,y-64)))
