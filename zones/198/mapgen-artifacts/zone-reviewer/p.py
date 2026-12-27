import json,re,math
W={}
for m in(14,15,16):
    s=open(f'maps/{m}/drawing.svg').read();W[m]=[]
    for t in re.findall(r'<path[^>]*>',s):
        if 'data-layer="walls"' not in t or 'data-pit' in t or 'ledge' in t: continue
        d=re.search(r' d="([^"]*)"',t)[1]; sub=[]
        for q in d.split('M')[1:]:
            pts=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',q)]
            if 'Z' in q: pts.append(pts[0])
            sub.append(pts)
        W[m]+=sub
    seg=[math.dist(a,b) for p in W[m] for a,b in zip(p,p[1:])]
    print(m,'segments',len(seg),'mean length',round(sum(seg)/len(seg),1), 'C' in s.split('<g')[1])
for p in json.load(open('passages.json'))['passages']:
    for m in p['maps']:
        x,y=p['px'][str(m)];r={}
        for ax in(0,1):
            c=(x,y)[ax];o=(x,y)[1-ax];hit=set()
            for w in W[m]:
                for a,b in zip(w,w[1:]):
                    if min(a[ax],b[ax])<=c<=max(a[ax],b[ax]) and a[ax]!=b[ax]:
                        v=a[1-ax]+(c-a[ax])/(b[ax]-a[ax])*(b[1-ax]-a[1-ax])
                        if abs(v-o)<16: hit.add(round(v,1))
            r['xy'[ax]]=sorted(hit)
        print(p['maps'],(x,y),m,r)
