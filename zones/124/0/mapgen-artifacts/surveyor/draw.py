import re,sys
from PIL import Image,ImageDraw
svg,trim,out=sys.argv[1:4]; b=[float(x) for x in sys.argv[4:8]]
bg=Image.open(sys.argv[8]).convert("RGB"); bx=[float(x) for x in sys.argv[9:12]] # u0 v0 side; picture margin 34
s=(bg.width-34-34)/bx[2] if len(sys.argv)<13 else float(sys.argv[12])
d=ImageDraw.Draw(bg)
for m in re.finditer(r'data-trace="%s"[^>]*? d="([^"]*)"'%trim,open(svg).read()):
    n=[float(x) for x in re.findall(r'-?[\d.]+',m[1])]
    p=[((n[i]/4-bx[0])*s+34,(n[i+1]/4-bx[1])*s+34) for i in range(0,len(n)-1,2)]
    d.line(p,fill=(255,40,220),width=3)
c=[(b[0]-bx[0])*s+34,(b[1]-bx[1])*s+34,(b[2]-bx[0])*s+34,(b[3]-bx[1])*s+34]
bg.crop([int(x) for x in c]).save(out)
