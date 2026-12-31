from PIL import Image
im=Image.open('heightmap.floor.webp').convert('RGBA');print(im.size)
def prof(name,pts):
    print(name,[(p,im.getpixel(p)) for p in pts])
prof('W',[(x,440) for x in range(566,790,8)])
prof('E',[(x,440) for x in range(1330,1552,8)])
prof('S',[(1056,y) for y in range(1470,1650,8)])
prof('N',[(1056,y) for y in range(196,420,8)])
prof('B',[(1056,y) for y in range(700,900,10)])
prof('G',[(1056,y) for y in range(1060,1300,8)])
