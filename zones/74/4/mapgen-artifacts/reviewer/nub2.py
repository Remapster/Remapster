from PIL import Image
for z in (2,4,5,8,9,16):
    try: im=Image.open(f'scratch/map-1106-856-1128-878-x{z}.png').convert('RGB')
    except Exception as e: print(z,e); continue
    print('zoom',z,im.size)
    # outermost column/row clearly darker than paper, on the wall (y=871) and at the corner (y=866..868)
    d=lambda x,y: 480-sum(im.getpixel((x,y)))
    for name,y in (('corner',867),('wall',871)):
        print('  ',name,[(round(1106+x/z,2),sum(im.getpixel((x,int((y-856)*z))))) for x in range(int(8*z),min(im.size[0],int(15*z)+1))][::max(1,z//4)])
