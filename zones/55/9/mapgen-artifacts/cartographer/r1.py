import json
t='floor-22 and floor-23 now carry data-covered="yes", so both ways past the caves have dashed sides. Their shapes are as they were.'
json.dump([{"id":i,"reply":"fixed","text":x,"changed":["floor-22","floor-23"]} for i,x in (("F001",t),("F004",t+" The sides now match those on 55/6 and 55/10 as the finding describes them; I cannot see those maps here."))],open('out/replies.json','w'),indent=1)
s=open('out/report.md').read()
s+='\n## Round r1\n\n- F001, F004: the ways past the two eastern passages (to 55/6 and 55/10) are marked as covered; their sides are dashed. Nothing else changed.\n'
open('out/report.md','w').write(s)
b=open('scratch/build.py').read()
b=b.replace("floor(a,[P(s)],'context',c)","floor(a,[P(s)],'context',c,' data-covered=\"yes\"' if a=='north-shore' else '')")
open('scratch/build.py','w').write(b)
