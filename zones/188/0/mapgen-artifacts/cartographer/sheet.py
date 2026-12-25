from PIL import Image,ImageDraw
import sys
n=sys.argv[2:]
W=800;H=600;c=3
s=Image.new('RGB',(W*c,H*((len(n)+c-1)//c)))
d=ImageDraw.Draw(s)
for i,k in enumerate(n):
    s.paste(Image.open(f'views/{k}.png').convert('RGB').resize((W,H)),(i%c*W,i//c*H)); d.text((i%c*W+5,i//c*H+5),k,fill='red')
s.save(f'views/{sys.argv[1]}.png')
