import subprocess
from PIL import Image,ImageDraw
S='''p10notch 1190,928 35 -5 7
p10notchb 1212,922 340 -5 7
p10notchc 1180,915 70 -5 7
p11notch 848,752 270 -5 8
p11notchb 842,768 300 -5 8
p11notchc 838,738 220 -5 8
deckE 1106,1172 100 -8 11.5
doorNE 1112,1178 60 -8 11.5
deckW 1100,1172 300 -8 12
deckS 1118,1186 150 -8 11.5
above 1130,1184 90 -89 24
hold 1135,1188 300 -10 9'''.split('\n')
W=Image.new('RGB',(1920,1920))
for i,s in enumerate(S):
    n,at,y,p,h=s.split();o=f'views/s_{n}.png'
    r=subprocess.run(['./mg','view','55/2','--at',at,'--yaw',y,f'--pitch={p}','--height',h,'--filter','dark','--size','640x480','--out',o],capture_output=True,text=True,stdin=subprocess.DEVNULL)
    if r.returncode: print(n,r.stderr[-300:]);continue
    im=Image.open(o).convert('RGB');ImageDraw.Draw(im).text((5,5),n,fill='red');W.paste(im,(i%3*640,i//3*480))
W.save('views/sheet2.png')
