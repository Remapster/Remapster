from PIL import Image,ImageDraw
R='./'
L=["1 832,978 0 -25","2 896,922 0 -25","2 1024,1042 0 -25","3 960,1042 0 -25","4 1088,914 0 -25","4 1024,978 0 -25","4 1008,812 315 -15","5 1088,914 0 -25","5 1024,1042 0 -25","6 1024,1138 0 -25","6 1024,1012 0 -25","7 1000,900 315 -25","7 960,1010 0 -25","7 1024,1074 0 -25","2 896,850 0 -20","7 1000,900 0 -20"]
S=Image.new('RGB',(4*560,4*440))
for k,l in enumerate(L):
  m,p,y,t=l.split(); a,b=p.split(',')
  im=Image.open(R+f'maps/{m}/views/view_{a}_{b}_yaw{y}_pitch{t}_low.png').convert('RGB').resize((560,420))
  x,yy=k%4*560,k//4*440; S.paste(im,(x,yy+20)); ImageDraw.Draw(S).text((x+4,yy+4),l,fill='white')
S.save(R+'scratch/pads.png')
