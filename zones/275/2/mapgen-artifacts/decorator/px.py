from PIL import Image
im=Image.open('preview/map.png').convert('RGB');k=im.width/2048
for n,p in dict(root_inside=(1091,898),floor=(1070,892),paper=(1150,950),pillar=(855,825)).items(): print(n,p,im.getpixel((int(p[0]*k),int(p[1]*k))))
