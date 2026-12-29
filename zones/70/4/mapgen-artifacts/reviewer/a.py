from PIL import Image
for z in (1,2,4,8):
    im=Image.open(f'views/map-1078-995-1134-1048-x{z}.png').convert('L')
    print('zoom',z)
    x0,x1=0,20; y0,y1=(4,28)
    for y in range(y0*z,y1*z, 1 if z<4 else 2):
        print(y//z+995,''.join('#' if im.getpixel((x,y))<90 else '+' if im.getpixel((x,y))<150 else '.' for x in range(x0*z,x1*z, 1 if z<4 else 2)))
