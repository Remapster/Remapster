import re
from PIL import Image, ImageDraw
import numpy as np
s=open('drawing.svg').read()
im=Image.new('L',(2048,2048),0)
ids=[]
for m in re.finditer(r'<path\b[^>]*>',s):
    t=m[0]; i=re.search(r'\bid="(floor-[^"]+)"',t); d=re.search(r'\bd="([^"]+)"',t)
    if not i or 'floor_field' not in t: continue
    ids.append(i[1])
    lay=Image.new('1',(2048,2048),0)
    for q in re.split(r'(?=M)',d[1]):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',q)]
        if len(n)<6 or len(n)%2: continue
        t2=Image.new('1',(2048,2048),0); ImageDraw.Draw(t2).polygon(list(zip(n[::2],n[1::2])),fill=1)
        lay=Image.fromarray(np.array(lay)^np.array(t2))
    im=Image.fromarray((np.array(im)>0)|np.array(lay)).convert('L')
F=np.array(im)>0
from scipy.ndimage import binary_erosion
E=binary_erosion(F,iterations=4)
print(ids, F.sum())
out=[]
for l in open('scratch/drops.txt'):
    m=re.match(r'\s+([\d.]+) yalm down \(.*?\), ([\d.]+) long\s+\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if m:
        h,L=float(m[1]),float(m[2]);x=(int(m[3])+int(m[5]))//2;y=(int(m[4])+int(m[6]))//2
        if E[y,x] : out.append((L,h,x,y,l.strip()[:70]))
out.sort(reverse=True)
print(len(out))
for o in out[:45]: print(o)
