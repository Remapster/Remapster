from PIL import Image
im=Image.open('walkable.floor-L0.png').convert('RGBA');print(im.size)
s=im.size[0]/2048
def show(n,x0,y0,x1,y1):
    print(n,x0,y0)
    for y in range(y0,y1): print(y,''.join('#' if im.getpixel((int((x+.5)*s),int((y+.5)*s)))[:4]!=im.getpixel((2,2)) else '.' for x in range(x0,x1)))
show('counterNW',778,1034,830,1078)
show('hub',1005,1055,1043,1122)
show('desk',992,1222,1056,1246)
show('stall',840,1256,870,1280)
show('ends',776,1270,800,1297)
