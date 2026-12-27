from PIL import Image
im=Image.open('preview/map.png').convert('RGB');k=im.size[0]/2048
for n,p in dict(north39=(1024,720),east39=(1280,1120),ne50=(1440,1408),loop57=(705,1320),wc60=(842,1450),we70=(606,1536),w50=(835,1060),climb=(925,933),sw=(882,966),paper=(1200,700)).items(): print(n,'#%02x%02x%02x'%im.getpixel((int(p[0]*k),int(p[1]*k))),end='  ')
print()
