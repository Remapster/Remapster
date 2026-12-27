import subprocess,re,sys,collections
boxes={'north':(250,114,310,224),'east':(296,224,366,302),'west':(110,232,148,260),'westn':(142,216,166,238),'marjS':(224,338,246,350),'cird':(312,293,334,318),'marj':(202,318,222,344),'se':(326,420,342,440)}
from PIL import Image
im=Image.open('views/none-tex-0-0-512.png').convert('L')
drawn=lambda u,v: im.getpixel((round(34+u*2.3438),round(34+v*2.3438)))<190
want=sys.argv[1:] or boxes
for n in want:
    b=boxes[n]; s=3 if n in('north','east') else 2
    pts=[(u,v) for v in range(b[1],b[3],s) for u in range(b[0],b[2],s) if drawn(u,v)]
    print(n,len(pts),flush=True)
    a=[str(x) for p in pts for x in p]
    subprocess.run(['./mg','extract','probe','273/1','--trim','tunnels','--r','0.3','--at']+a,capture_output=True,text=True)
    t=open('scratch/probe.txt').read()
    print('##',n,'cell = R/U floor low (ceiling lowest surface over floor+1.5)')
    d={}
    for blk in t.split('\nprobe ')[1:] if not t.startswith('probe ') else ('\n'+t).split('\nprobe ')[1:]:
        m=re.search(r'at \((\d+), (\d+)\)',blk)
        fl=[(float(x),y) for x,y in re.findall(r'main \| -?\d+ \| (-?[\d.]+) \| (\w+)',blk)]
        su=[float(x) for x in re.findall(r'^ +(-?[\d.]+) \| 0:',blk.split('surfaces over')[1],re.M)]
        if not fl: continue
        lo=min(fl); r='R' if any(y!='unreached' for x,y in fl) else 'U'
        d[int(m[1]),int(m[2])]=(r,lo[0],max(su) if su else None)
    for v in range(b[1],b[3],s):
        row=[(u,d[u,v]) for u in range(b[0],b[2],s) if (u,v) in d]
        if row: print(v,' '.join(f"{u}:{r}{lo:.0f}/{'' if h is None else round(h)}" for u,(r,lo,h) in row),flush=True)
