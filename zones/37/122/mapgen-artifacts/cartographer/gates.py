import subprocess
from PIL import Image, ImageDraw
g=[(768,784,'h'),(1280,784,'h'),(1024,784,'h'),(640,912,'v'),(896,912,'v'),(1152,912,'v'),(1408,912,'v'),(768,1040,'h'),(1280,1040,'h'),(896,1040,'h'),(1152,1040,'h'),(640,1168,'v'),(896,1168,'v'),(1152,1168,'v'),(1408,1168,'v')]
hi={(768,784):168,(1280,784):168,(640,912):168,(1408,912):168}
o=Image.new('RGB',(6*320,5*262)); d=ImageDraw.Draw(o); i=0
for x,y,k in g:
  for s in (-1,1):
    ax,ay=(x+s*26,y) if k=='h' else (x,y+s*26)
    yaw={('h',-1):90,('h',1):270,('v',-1):180,('v',1):0}[(k,s)]
    h=hi.get((x,y),162)
    p='views/g%d.png'%i
    r=subprocess.run(['./mg','view','37','122','--at',f'{ax},{ay}','--height',str(h),'--yaw',str(yaw),'--out',p],capture_output=True,text=True)
    if r.returncode: print(r.stderr)
    X,Y=i%6*320,i//6*262
    o.paste(Image.open(p).convert('RGB').resize((320,240)),(X,Y+22)); d.text((X+4,Y+4),f'{x},{y} from {ax},{ay}',fill='white'); i+=1
o.save('views/gates.png')
