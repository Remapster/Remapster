import json
p='out/handoff.json'; d=[e for e in json.load(open(p)) if e['id']!='dwelling-gallery']
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
a=s.index('- The gallery in the dwelling'); b=s.index('\n',a)+1
s=s[:a]+s[b:]
s=s.replace('round r0','rounds r0 and r1')
s+='''
## Round r1
- The cartographer added the two ledges of the gallery in the dwelling (F001). Their gap in the north-west lies where the steps are, so the steps stay as they were. The handoff entry about the gallery is settled and taken out.
- Nothing else in the floorplan changed, and nothing else in the decor.
'''
open(p,'w').write(s)
