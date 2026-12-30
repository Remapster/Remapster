import json
p='out/labels.json'; d=json.load(open(p)); L={l['id'][-4:]:l for l in d['labels']}
b=L['z3m4']; ax,ay=b['anchor']['map']
b['label']['offset']=[round(1230-ax,1),round(1475-ay,1)]
b['leader']['points']=[[round(x-ax,1),round(y-ay,1)] for x,y in [(1107,1080),(1166,1122),(1229,1466.6)]]
b['note']="brief: exit z3m4. It carries the one name of all seven ways into the shrine (E-05), with a leader (N-03): with its number the name fits nowhere at the dome or the ring. The anchor is in the dome, on the line of this exit's arrow, for the leader's dot; gap -80 keeps the arrow at the exit, 1100,1108"
n=L['z3m0']; n['note']="exits.json: the exit label compose generates (rid:z3m0>z4y1, z3m2>z4y3, z3m4>z4y5). arrow only: named by exit.zone_line:z3m4 (E-05)"
for l in d['labels']:
    if l is not b and l is not n: l['note']=l['note'].replace('named by exit.zone_line:z3m0','named by exit.zone_line:z3m4')
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
