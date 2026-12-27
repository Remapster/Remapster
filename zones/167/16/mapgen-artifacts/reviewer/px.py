from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in[("entr top",620,1248),("entr mid",553,1249),("west leg low",544,1188),("E-9 flat",620,1120),("hall",1000,928),("L chamber",1470,896),("ring",1270,890),("stairs down top",842,1120),("bottom",864,1148),("corr",992,1050)]:
    print(n,'#%02x%02x%02x'%im.getpixel((x-64,y-64)))
