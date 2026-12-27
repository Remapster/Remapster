import re,json
p='out/decor.svg'; s=open(p).read()
W='743,917 C749,919 752,923 752,928 C752,933 749,938 743,940'
E_='1305,917 C1299,919 1296,923 1296,928 C1296,933 1299,938 1305,940'
for i,d in {'west-pool':f'M{W} L731,936 L728,928 L732,922 L739,918 Z','west-pool-edge':'M'+W,'east-pool':f'M{E_} L1317,936 L1320,928 L1316,922 L1309,918 Z','east-pool-edge':'M'+E_}.items():
    s,n=re.subn(r'(id="water\.%s"[^>]* d=")[^"]*'%i, lambda m:m.group(1)+d, s); assert n==1
open(p,'w').write(s)
h=[x for x in json.load(open('out/handoff.json')) if x['id']!='pool-shores']
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F006","reply":"fixed","text":"Both shores are now one bowed line from wall to wall, along the cartographer's new floor edge: west from (743, 917) by (752, 928) to (743, 940), east mirrored from (1305, 917) by (1296, 928) to (1305, 940). The water is filled up to it. I cannot see 196/15 from here, so the likeness is to the description.","changed":["water.west-pool","water.west-pool-edge","water.east-pool","water.east-pool-edge"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; r=open(p).read()
r=r.replace('''round r0

There were no remarks and no findings.''','''round r1

## This round

- **F006**, fixed: the shore of both ponds is one bowed line from wall to wall, along the cartographer's new floor edge, and the water is filled up to it. 196/15 is not in the sandbox, so I followed the description of its pool.
- The wider covered ways and the changed corner chambers touch nothing of the decor.

There are no remarks.''').replace('''- The shore of both ponds is angular, as the floor is. Rounding it is up to the cartographer (handoff `pool-shores`).
''','')
open(p,'w').write(r)
