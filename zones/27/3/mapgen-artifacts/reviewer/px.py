from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for p in [(1536,1000),(1520,1024),(1540,1040),(1536,1050),(519,1000),(519,1024),(519,1050),(500,1000)]:
    print(p,'#%02x%02x%02x'%im.getpixel((p[0]-64,p[1]-64)))
