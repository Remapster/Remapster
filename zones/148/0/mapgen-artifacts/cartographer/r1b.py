import json
W="At the sides (x 1179 to 1180, and x 1249) the rise is split into two steps of 0.6 to 1.1 yalm within about 0.6 yalm, which may be why the walkable data runs on across both."
h=json.load(open('out/handoff.json'))
e=[e for e in h if e['id']=='ledges-one-way'][0]
a,_=e['text'].split(' The walkable data does run on'); e['text']=a+' '+W+' It is steep rock all the way across, with no ramp, but whether nobody can climb it at the sides is not proven.'
json.dump(h,open('out/handoff.json','w'),indent=1)
r=json.load(open('out/replies.json'))
r[0]['text']="Measured again, at half-px steps along lines across both: the rise is 1.3 to 1.7 yalm from wall to wall. One natural ledge line now crosses each tunnel, ending on points of the walls beside it; the floor goes on at both sides. "+W+" So the ledges are right, but the one-way reading is slightly less sure there; it matters for F002."
json.dump(r,open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace('The rock faces are 1.1 to 1.7 yalm high, wall to wall, with no ramp.','The rock faces rise 1.3 to 1.7 yalm, wall to wall, with no ramp.').replace('DROPS beside','10 beside')
t=t.replace('though the heights say nobody can climb them. If','though the full rise is over the climb of 1.0. '+W+' If')
open('out/report.md','w').write(t)
