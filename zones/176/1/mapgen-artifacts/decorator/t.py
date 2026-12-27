from PIL import Image
v='views/texture.caves-'
im=Image.new('RGB',(1500,1450),'white')
for n,p in (('1690-1710-1780-1800',(0,0)),('1510-1410-1580-1480',(820,0)),('720-770-790-840',(0,815)),('1290-690-1340-740',(820,815))):
    im.paste(Image.open(v+n+'-x9-filter-dark.png').convert('RGB'),p)
im.save('scratch/t.png')
