import sys
from PIL import Image,ImageDraw
out,W=sys.argv[1],int(sys.argv[2]);fs=sys.argv[3:]
P=[];x=y=h=0
for f in fs:
    i=Image.open(f).convert('RGB')
    if x+i.width>W:x=0;y+=h+4;h=0
    P.append((x,y,f,i));x+=i.width+6;h=max(h,i.height+14)
o=Image.new('RGB',(W,y+h),'white');d=ImageDraw.Draw(o)
for x,y,f,i in P:o.paste(i,(x,y+13));d.text((x,y),f.split('maps/')[-1][:95],fill='black')
o.save(out);print(o.size)
