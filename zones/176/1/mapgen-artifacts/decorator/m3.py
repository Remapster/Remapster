from PIL import Image
im=Image.new('RGB',(1940,1660))
v='views/'
im.paste(Image.open(v+'texture.caves-940-980-1070-1100-x8-filter-detail-gamma2.png').convert('RGB'),(0,0))
im.paste(Image.open(v+'texture.caves-1370-890-1480-1000-x8-filter-detail-gamma2.png').convert('RGB'),(1050,0))
im.paste(Image.open(v+'v2.png').convert('RGB'),(0,970))
im.paste(Image.open(v+'v3.png').convert('RGB'),(910,970))
im.save('scratch/m3.png')
