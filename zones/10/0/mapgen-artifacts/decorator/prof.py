from PIL import Image
im=Image.open('heightmap.corridor.webp'); print(im.mode,im.size)
im=im.convert('RGBA') if im.mode not in('L','LA','I;16') else im
p=im.load()
def r(name,pts):
    print(name); last=None;out=[]
    for k,x,y in pts:
        v=p[x,y]
        if v!=last: out.append(f"{k}:{v[0] if isinstance(v,tuple) else v}")
        last=v
    print(' '.join(out))
r('north arm y448',[(x,x,448) for x in range(1040,1290)])
r('down x1244',[(y,1244,y) for y in range(405,670)])
r('south x1244',[(y,1244,y) for y in range(800,1645)])
r('s arm y1600',[(x,x,1600) for x in range(720,1290)])
r('w arm x764',[(y,764,y) for y in range(1400,1645)])
r('hall y740',[(x,x,740) for x in range(1160,1330)])
