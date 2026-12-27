from PIL import Image
i=Image.open('preview/map.png').convert('RGB'); k=i.width/2048
print(' '.join(f"{n}:{i.getpixel((int(x*k),int(y*k)))[2]}" for n,x,y in [('Wroom0',864,1056),('Winner0',928,1050),('stacked0',914,1000),('stackedE0',1105,1070),('Eroom0',1184,992),('Eentr0',1240,992),('entrtop',1280,840),('N-16',992,864),('S-16',1056,1184),('plat-16',1024,1020),('corner-8',864,864),('balcN',992,962),('balcW0',962,985),('stairN',1024,972)]))
