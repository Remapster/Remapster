from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,p in dict(hall=(1408,1300),hall2=(1395,1380),corridor_top=(1410,1210),mid=(1340,1152),crossing=(1024,1026),tunnel_low=(641,835),tunnel_mid=(641,797),tunnel_hi=(505,720)).items():
    print(n,'#%02x%02x%02x'%im.getpixel((p[0]-64,p[1]-64)))
