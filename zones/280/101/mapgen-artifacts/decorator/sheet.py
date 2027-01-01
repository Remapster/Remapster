import sys
from PIL import Image
out,w,*fs=sys.argv[1:]
ims=[Image.open(f).convert('RGB') for f in fs]; w=int(w)
ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
rows=[ims[i:i+2] for i in range(0,len(ims),2)]
S=Image.new('RGB',(2*w,sum(max(i.height for i in r) for r in rows)));y=0
for r in rows:
    for k,i in enumerate(r): S.paste(i,(k*w,y))
    y+=max(i.height for i in r)
S.save(out)
