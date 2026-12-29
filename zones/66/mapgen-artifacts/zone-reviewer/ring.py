import glob,re
from PIL import Image
for m in range(1,11):
    fs=glob.glob(f'maps/{m}/views/steps*-700-640-1360-1330-x2.png')
    if not fs: continue
    im=Image.open(fs[0]).convert('RGB');W,H=im.size;px=im.load()
    B={(x,y) for x in range(W) for y in range(H) if px[x,y][2]>150 and px[x,y][0]<110}
    r=[]
    while B:
        s=[B.pop()];c=list(s)
        while s:
            x,y=s.pop()
            for dx in(-1,0,1):
                for dy in(-1,0,1):
                    q=(x+dx,y+dy)
                    if q in B:B.remove(q);s.append(q);c.append(q)
        xs=[p[0] for p in c];ys=[p[1] for p in c];w=max(xs)-min(xs);h=max(ys)-min(ys)
        if 9<=w<=16 and 9<=h<=16 and len(c)<.62*w*h*1.2:
            cx,cy=(max(xs)+min(xs))/2,(max(ys)+min(ys))/2
            if not any(abs(a-cx)<2 and abs(b-cy)<2 for a,b in c): r.append((round(700+cx/2),round(640+cy/2),round(w/2)))
    print(m,sorted(r))
for m in (1,2,3,4,5,6,7,8,9,10):
    d=open(f'maps/{m}/drawing.svg').read()
    from collections import Counter
    print(m,Counter(re.findall(r'class="([^"]*)"',d)))
    ids=[re.search(r' id="([^"]*)"',x)[1] for x in re.findall(r'<[^>]*class="[^"]*(?:stair|step|trail|decoration)[^>]*>',d) if ' id=' in x]
    print('   ',ids)
