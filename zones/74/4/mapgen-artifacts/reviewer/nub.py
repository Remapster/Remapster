from PIL import Image
for z in (2,4,5,8,9,16):
    im=Image.open(f'scratch/map-1106-856-1128-878-x{z}.png').convert('RGB')
    dark=lambda x,y: sum(im.getpixel((x,y)))<200
    W,H=im.size
    xs=[x for x in range(W) for y in range(int(H*.8)) if dark(x,y)]; ys=[y for x in range(W) for y in range(int(H*.8)) if dark(x,y)]
    col=[x for x in range(W) if dark(x,int(15*z))]
    row=[y for y in range(int(H*.8)) if dark(int(3*z),y)]
    print(z,'right edge max',1106+(max(xs)+1)/z,'wall right',1106+(max(col)+1)/z,'| top min',856+min(ys)/z,'wall top',856+min(row)/z)
