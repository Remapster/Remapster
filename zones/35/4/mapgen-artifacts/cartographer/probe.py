from PIL import Image
im=Image.open('walkable.floor-L0.png');print(im.size,im.mode,im.info)
im=im.convert('RGBA');s=im.size[0]/2048
for y in range(554,600):
    print(y,''.join('#' if (lambda p:p[3]>0 and sum(p[:3])>0)(im.getpixel((int((x+.5)*s),int((y+.5)*s)))) else '.' for x in range(868,1086)))
