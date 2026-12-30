import re,subprocess,numpy as np
from PIL import Image
from scipy import ndimage as nd
f='views/'+[x for x in __import__('os').listdir('views') if x.startswith('texture.L0-512-512') and x.endswith('x3.png')][0]
im=np.array(Image.open(f).convert('L')).astype(float)
bg=nd.median_filter(im[::1,::1],size=21)
dark=bg<150
l,n=nd.label((im-bg>45)&dark)
B=[]
for i,s in enumerate(nd.find_objects(l),1):
    h=s[0].stop-s[0].start;w=s[1].stop-s[1].start;a=(l[s]==i).sum()
    if 4<=a and h<=12 and w<=12 and .6<h/w<1.7: B.append((512+(s[1].start+w/2)/3,512+(s[0].start+h/2)/3,a))
B=np.array(B);print(len(B),'spots')
exec(open('scratch/cry.py').read().split("t=open")[0].split("im=")[0])
t=open('decor.svg').read();P=[]
for m in re.finditer(r'id="(trunk-\d+)".*? d="M(\d+),(\d+)',t): P.append((m[1],int(m[2])+7,int(m[3])-5))
for m in re.finditer(r'id="(tree-\d+)".*?x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',t): P.append((m[1],float(m[2])+float(m[4])/2,float(m[3])+float(m[5])-4))
for r in P:
    d=np.hypot(B[:,0]-r[1],B[:,1]-r[2]);print(r[0],(d<20).sum(),(d<32).sum(),end=' | ')
