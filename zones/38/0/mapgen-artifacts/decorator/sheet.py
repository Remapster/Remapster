from PIL import Image,ImageDraw
import glob
f=[p for p in sorted(glob.glob('scratch/v_*.png')) if 'v_out' not in p]
for n in range(0,len(f),9):
    s=Image.new('RGB',(1440,1008))
    for i,p in enumerate(f[n:n+9]):
        im=Image.open(p).convert('RGB').resize((480,315)); ImageDraw.Draw(im).text((4,4),p,fill='red'); s.paste(im,(i%3*480,i//3*336))
    s.save(f'scratch/sheet{n//9}.png')
a=Image.new('RGB',(1800,600));a.paste(Image.open('scratch/v_out.png').convert('RGB'),(0,0));a.paste(Image.open('scratch/v_oute.png').convert('RGB'),(900,0));a.save('scratch/sheetout.png')
