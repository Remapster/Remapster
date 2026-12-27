s=open('scratch/mk.py').read().replace("{950+i}","{9500+i}"); open('scratch/mk.py','w').write(s)
import re,json
l=json.load(open('scratch/l1.json')); l=[[g,e.replace('ledge-950"','ledge-9500"').replace('ledge-951"','ledge-9501"')] for g,e in l]; json.dump(l,open('scratch/l1.json','w'))
s=open('scratch/draw.py').read()
a="        cnt+=1; pre='ledge'"
i=s.index(a); j=s.index("\n",s.index("out[g].append((1,",i))
s=s[:i]+"""        pre='ledge' if t in('k17','k12','k23','k26','k36') else 'wall'
        hid=l.intersection(UP); vis=l.difference(UP)
        for part,lay in ((vis,'walls'),(hid,'walls-hidden')):
            for q in (part.geoms if hasattr(part,'geoms') else [part]):
                if q.is_empty or q.geom_type!='LineString' or q.length<4: continue
                c=[tuple(int(round(v)) for v in w) for w in q.coords]; c=[w for n,w in enumerate(c) if n==0 or w!=c[n-1]]
                if len(c)<2: continue
                cnt+=1
                out[g].append((1,f'<path id="{pre}-{900+cnt}" class="{klass}" data-layer="{lay}" d="{d(c,c[0]==c[-1])}"/>'))"""+s[j:]
s=s.replace("out=defaultdict(list)\n","""out=defaultdict(list)
UP=shapely.union_all([Polygon([tuple(map(float,t.split(','))) for t in re.findall(r'-?\\d+,-?\\d+',e)]) for _,e in json.load(open('scratch/l1.json')) if 'floor-L1' in e])
""",1)
open('scratch/draw.py','w').write(s)
g=open('scratch/go.sh').read(); g='\n'.join(x for x in g.split('\n') if not x.startswith('for b')).replace('head -60','head -30').replace('grep -v "^[0-9]"','grep odd || true'); g=g.replace('head -30 scratch/finish.txt','cut -c1-260 scratch/finish.txt | head -45'); open('scratch/go.sh','w').write(g)
