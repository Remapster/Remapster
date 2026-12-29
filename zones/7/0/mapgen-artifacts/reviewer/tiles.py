# tiles.py zoom r out x,y ... : crops of the clean map in a contact sheet
import sys,subprocess,glob,os
from PIL import Image,ImageDraw
z=int(sys.argv[1]);r=int(sys.argv[2]);out=sys.argv[3];maps=sys.argv[4];T=[]
for a in sys.argv[5:]:
    x,y=map(int,a.split(','))
    o=subprocess.run(['./xi','crop','7','0',f'{x-r},{y-r}',f'{x+r},{y+r}','--zoom',str(z),'--maps',maps],capture_output=True,text=True).stdout
    p=[l.split('.png')[0]+'.png' for l in o.splitlines() if '.png' in l][-1]
    im=Image.open(p).convert('RGB'); ImageDraw.Draw(im).text((4,4),a,fill='red'); T.append(im)
w,h=T[0].size;n=4 if len(T)>6 else 3
S=Image.new('RGB',(n*(w+6),-(-len(T)//n)*(h+6)))
for i,t in enumerate(T): S.paste(t,(i%n*(w+6),i//n*(h+6)))
S.save(out);print(S.size)
