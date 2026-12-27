from PIL import Image
im=Image.open('preview/map.png').convert('RGB');s=im.size[0]/2048;print(im.size)
for p in [(1024,1024),(992,965),(965,927),(930,880),(928,840),(925,1085),(880,1126),(866,1145),(700,1000)]:print(p,im.getpixel((int(p[0]*s),int(p[1]*s))))
