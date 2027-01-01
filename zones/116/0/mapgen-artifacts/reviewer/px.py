from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
p=lambda x,y:im.getpixel((x-64,y-64))
print('F005 y1262',[(x,p(x,y)) for y in [1262] for x in range(788,816,3)])
print('F005 x816',[(y,p(816,y)) for y in range(1270,1292,3)])
print('F007 y541',[(x,p(x,541)) for x in range(658,712,3)])
