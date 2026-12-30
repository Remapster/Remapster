s=open('scratch/pond.py').read()
s=s.replace("L=math.dist(b,c); t1=tan(a,b,c,L); t2=tan(b,c,d,L)","L=math.dist(b,c); k=lambda p:.45 if p==(808,1191) else 1\n        t1=tan(a,b,c,L*k(b)); t2=tan(b,c,d,L*k(c))")
open('scratch/pond.py','w').write(s)
import json
p='out/labels.json'; d=json.load(open(p))
N={'z366':'above the arrow at the end of the drawn tunnel; name and number between the grid lines y 704 and 832',
'z368':"its tunnel runs under the desert, so no arrow: a leader to the tunnel's mouth in the sunken court (E-08); name and number between the grid lines y 1344 and 1472, moved right so that the leader slants away from the tunnel and crosses the cliff once",
'z36a':"its tunnel runs under the desert, so no arrow: a leader to the tunnel's mouth in the sunken court (E-08); wrapped and set to the right, so that name and number stand clear of the sand pits, the court and the tunnel, and the name does not read on from Cloister of",
'z36c':"its tunnel runs under the desert, so no arrow: a leader to the tunnel's mouth in the sunken court (E-08); moved west of the court, the one side where the leader crosses a single line"}
for l in d['labels']:
    k=l['id'].split(':')[-1]
    if k in N: l['note']=l['note'].split(';')[0]+'; '+N[k]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
h=json.load(open('out/handoff.json'))
h=[x for x in h if x['id']!='cloister-label-tight']
for x in h:
    if x['id']=='oasis-label-moved': x['text']="The game map prints The Oasis of Garidav far to the south-east with a long leader. That leader would cross a sunken court, the south exit's leader and the cliff, so the name stands beside the pond, wrapped and one type smaller."
h+=[{"id":"middle-exit-box","for":["reviewer"],"applies_to":{"box":[990,960,1194,1088]},"text":"svgq.py labels reports the box of the middle Quicksand Caves (exit.zone_line:z36a) on the court and the tunnel, and svgq.py leaders reports its leader on its own label. Both measure one box round the wide first line and the lines under it. The letters are set to the right and are clear of the court, the tunnel, the pit ledge-4 and the leader."},
{"id":"south-exit-leader-start","for":["reviewer"],"applies_to":{"box":[970,1228,1034,1386]},"text":"The leader of the south Quicksand Caves (exit.zone_line:z368) starts at the east corner of the tunnel's mouth, 979,1236, on the end of the court's wall. From the middle of the mouth it would cross the dashed side as well as the cliff, two lines."},
{"id":"pond-edge-layer","for":["reviewer"],"applies_to":{"feature":"pond.garidav.edge"},"text":"The edge of the pond is on decorations, not on water: under the floor, the straight pieces of the hole in floor-1 would cut it. The water itself reaches about 2 px under the floor."}]
json.dump(h,open('out/handoff.json','w'),indent=2); open('out/handoff.json','a').write('\n')
