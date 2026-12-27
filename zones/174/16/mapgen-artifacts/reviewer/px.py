from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,(x,y) in {'west top 0y':(720,895),'west -8y':(672,960),'west -14':(690,1010),'chamber':(800,990),'s hall -20':(1050,1030),'n hall -30':(1110,820),'NW':(990,780),'E':(1300,940),'SE':(1250,1150),'passage E':(1360,1150)}.items(): print(n,im.getpixel((x-64,y-64)))
