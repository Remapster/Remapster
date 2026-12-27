import re,sys
from PIL import Image,ImageDraw
svg=open(sys.argv[1] if len(sys.argv)>1 else 'views/walls-all.svg').read(); S=9; X,Y,N=955,955,140
seen=[]
for t in ('base','turn1','turn4','turn8'):
    im=Image.new('RGB',(N*S,N*S),'white'); d=ImageDraw.Draw(im)
    for m in re.finditer(r'<path [^>]*>',svg):
        p=m.group(0); own=re.search(r'data-trace="(\w+)"',p).group(1); also=(re.search(r'data-also="([^"]*)"',p) or [0,''])[1].split()
        if t!=own and t not in also: continue
        pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',re.search(r' d="([^"]*)"',p).group(1))]
        pts=[((x-X)*S,(y-Y)*S) for x,y in pts]
        kind='cliff' in p
        d.line(pts,fill='red' if kind else 'blue',width=3)
        h=re.search(r'data-h="([^"]*)"',p)
        d.text(pts[len(pts)//2],h.group(1) if h else '',fill='black')
    seen.append(im)
o=Image.new('RGB',(2*N*S,2*N*S)); [o.paste(i,((k%2)*N*S,(k//2)*N*S)) for k,i in enumerate(seen)]
o.resize((1700,1700)).save('views/zoom.png')
