import subprocess
from PIL import Image
import re
V=[(1120,840),(1120,888),(800,1032),(800,1080),(928,1160),(928,1208),(1312,1032),(1312,1080),(1120,1224),(1120,1272)]
H=[(648,1120),(696,1120),(968,928),(1000,928),(1032,928),(1080,928),(840,992),(888,992),(1032,992),(1080,992),(968,1120),(1016,1120),(840,1248),(888,1248),(1160,1184),(1208,1184)]
tiles=[]
for k,L in(('V',V),('H',H)):
  for x,y in L:
    o=subprocess.run(['./xi','crop','167','16',f'{x-16},{y-16}',f'{x+16},{y+16}','--zoom','8','--maps','texture'],capture_output=True,text=True).stdout
    p=re.findall(r'(/\S+\.png)',o)[-1]
    im=Image.open(p).convert('L'); tiles.append((im,x,y))
    for off in(0,):
      f=[im.getpixel((i,128) if k=='V' else (128,i)) for i in range(256)]
      base=(x if k=='V' else y)-16
      r=[];s=0
      for i in range(1,257):
        if i==256 or (f[i]>235)!=(f[s]>235):
          r.append(('wall' if f[s]>235 else 'open',base+s/8,base+i/8)); s=i
      print(k,x,y,r)
s=Image.new('L',(260*7,260*4))
for i,(im,x,y) in enumerate(tiles): s.paste(im,((i%7)*260,(i//7)*260))
s.save('scratch/v/tiles.png')
