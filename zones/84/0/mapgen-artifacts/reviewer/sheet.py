from PIL import Image, ImageDraw
import glob
G="2c0 2c1 2c2 2c3 2c4 2c5 2c6 2c7 2c8 2c9 2ca".split()
for n,part in enumerate((G[:6],G[6:])):
    S=Image.new('RGB',(3*480,len(part)*300))
    for r,g in enumerate(part):
        m=glob.glob(f'scratch/g{g}/*.png')[0]
        for c,f in enumerate((m,f'scratch/v_{g}_0.png',f'scratch/v_{g}_180.png')):
            try: im=Image.open(f).convert('RGB')
            except Exception as e: print(e); continue
            im.thumbnail((480,300)); S.paste(im,(c*480,r*300))
        ImageDraw.Draw(S).text((5,r*300+5),g,fill='red')
    S.save(f'scratch/sheet{n}.png')
