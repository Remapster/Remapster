from PIL import Image, ImageOps
im=Image.open('scratch/ridge.webp/map-680-1020-920-1260-x4.png').convert('RGB')
c=im.crop((0,0,960,960)); ImageOps.autocontrast(c.convert('L'),cutoff=(25,1)).save('scratch/ridge_c.png')
px=im.load()
for y in (1058,1062,1076,1090,1096,1104,1115): print(y,[px[(x-680)*4+1,(y-1020)*4+1] for x in range(748,766,2)])
