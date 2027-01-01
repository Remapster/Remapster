from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
h=None
for n,x,y in [('low end',975,967),('low end b',1000,962),('c1',1018,964),('after',1034,975),('ramp',1036,1000),('hall',1010,1130),('G-8 fork',850,1000),('ramp G8',905,1050),('upper NW',880,780),('I-6',1110,745),('high end',1035,905),('high t',990,890),('T top',965,800),('SW',760,1180),('SE',1240,1080)]:
    print(n,x,y,'#%02x%02x%02x'%im.getpixel((x-64,y-64)))
