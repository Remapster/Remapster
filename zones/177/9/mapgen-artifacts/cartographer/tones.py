from PIL import Image
im=Image.open('preview/map.png').convert('RGB'); k=2
for n,x,y in [('corr',1024,1185),('eastN',1024,1225),('east',1024,1250),('midE',1000,1280),('mid',966,1280),('midW',930,1280),('west',896,1255),('westN',896,1222),('ctx',896,1204)]:
    print(n,im.getpixel((x*k,y*k)))
