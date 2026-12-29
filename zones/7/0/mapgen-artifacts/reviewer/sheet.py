from PIL import Image,ImageDraw
import glob,sys
fs=sorted(glob.glob('scratch/v/*.png'))
for k in range(0,len(fs),12):
    W=Image.new('RGB',(4*480,3*360))
    for j,f in enumerate(fs[k:k+12]):
        W.paste(Image.open(f).convert('RGB').resize((480,360)),(j%4*480,j//4*360)); ImageDraw.Draw(W).text((j%4*480+5,j//4*360+5),f[-6:-4],fill='red',font_size=30)
    W.save(f'scratch/sheet{k//12}.png')
