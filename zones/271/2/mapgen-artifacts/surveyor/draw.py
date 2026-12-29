import re,sys
from PIL import Image,ImageDraw
s=open('views/walls-all.svg').read()
S=2.4; X0,Y0=830,700
im=Image.open('views/caves-tex-200-170-145.png').convert('RGB')
out=Image.new('RGB',(int(520*S),int(540*S)),'white'); d=ImageDraw.Draw(out)
n=0
for p in re.findall(r'\sd="([^"]+)"',s):
    for sub in re.split(r'(?=M)',p):
        v=[float(a) for a in re.findall(r'-?\d+\.?\d*',sub)]
        if len(v)<4 or re.search('[a-ln-z]',sub): print('?',sub[:80]) if sub.strip() else None; 
        pts=[((v[i]-X0)*S,(v[i+1]-Y0)*S) for i in range(0,len(v)-1,2)]
        if len(pts)>1:
            c=['red','blue','green','purple','orange','black'][n%6]; d.line(pts,fill=c,width=3); n+=1
            for q in (pts[0],pts[-1]): d.ellipse([q[0]-5,q[1]-5,q[0]+5,q[1]+5],outline=c)
for x in range(840,1350,40): d.text(((x-X0)*S,2),str(x),fill='black')
for y in range(720,1240,40): d.text((2,(y-Y0)*S),str(y),fill='black')
out.save('scratch/walls.png'); print(n)
