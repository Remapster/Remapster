import re,sys
from PIL import Image,ImageDraw
b=Image.new('RGB',(2100,980),'white');d=ImageDraw.Draw(b)
for k,f in enumerate(['scratch/w1.svg','scratch/w2.svg']):
  for p in re.findall(r'<path[^>]*?\sd="([^"]+)"',open(f).read()):
    pts=[]
    for a,x,y in re.findall(r'([ML])\s*([\d.]+)[, ]([\d.]+)',p):
      q=((float(x)-770)*2+k*1040,(float(y)-750)*2)
      if a=='L': d.line([pts[-1],q],fill='black',width=4)
      pts.append(q)
    if ' Z' in p or p.endswith('Z'): d.line([pts[-1],pts[0]],fill='black',width=4)
b.save('scratch/walls12.png')
ims=[Image.open('views/'+n+'_low.png').convert('RGB') for n in ['view_920_928_yaw270_pitch-10','view_868_880_yaw190_pitch-5','view_1120_990_yaw90_pitch-5','view_970_1056_yaw270_pitch-5']]
w,h=ims[0].size
s=Image.new('RGB',(w*2,h*2))
for i,m in enumerate(ims): s.paste(m,(i%2*w,i//2*h))
s.save('scratch/views4.png')
