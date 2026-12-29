import json
p='out/decor.svg'; s=open(p,newline='').read()
for a,b in [
 ('x="1156.0" y="1010.0" width="36.0" height="34.0"/>','x="1194.0" y="990.0" width="36.0" height="34.0"/>'),
 ('x="1176.9" y="1032.6" width="34.2" height="32.3" transform="translate(2388 0) scale(-1 1)"/>','x="1168.9" y="1029.6" width="34.2" height="32.3" transform="translate(2372 0) scale(-1 1)"/>')]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w',newline='').write(s)
p='out/handoff.json'; h=json.load(open(p))
e=[x for x in h if x['id']=='hills-moved'][0]
e['text']=e['text'].split(' The two hills at')[0]+" The two hills south and east of the east basin, hill-13 at (1212, 1022) and hill-14 at (1186, 1060), stand where the remark hills-stay puts them; the bare land south of ledge-10 is meant."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; r=open(p).read()
i=r.index('No remarks and no findings'); j=r.index('**On the map:**')
r=r[:i]+"""One remark, hills-stay, and no open findings. The decor of the last run was the start.

**hills-stay: done.** hill-13 and hill-14 are back where they were before the correction of the ledge, with the values the remark gives: hill-13 with its foot at (1212, 1022), hill-14 with its foot at (1186, 1060), mirrored. Nothing else in the decor or the labels changed.

"""+r[j:]
open(p,'w').write(r)
