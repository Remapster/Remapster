from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,p in dict(main=(1216,900),plat_stone=(960,768),bridge=(1325,641),bridge2=(1365,1409),hall=(880,1090),lower=(1344,600),ramp=(1290,641),stone2=(1090,900)).items(): print(n,p,im.getpixel((p[0]-64+3,p[1]-64)))
