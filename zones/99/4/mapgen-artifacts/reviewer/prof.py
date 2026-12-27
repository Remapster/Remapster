from PIL import Image
ims={n:Image.open(f'views/{n}-900-640-1084-890-x4.png').convert('L') for n in ('map','original')}
def g(n,x,y): return ims[n].getpixel(((x-900)*4,(y-640)*4))
for name,pts in {'below terrace x=970':[(970,y) for y in range(696,732,3)],'below bridge x=950':[(950,y) for y in range(738,790,4)],'above bridge x=950':[(950,y) for y in range(690,732,4)],'south wall y=800':[(x,800) for x in range(940,976,4)]}.items():
    print(name)
    for n in ims: print('  ',n,[g(n,*p) for p in pts])
