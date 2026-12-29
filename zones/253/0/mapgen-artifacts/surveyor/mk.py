import json
d=json.load(open('out/trim.json'))
t=d['trims'][0]
t['ops'].append({"op":"drop","names":["enkei_coi01_m","enkei_coo01_m","enkei_st01_m","enkei_st02_m"],"why":"scratch test"})
t['ops'].append({"op":"drop","names":["jyu*"],"why":"scratch test"})
d['trims']=[t];json.dump(d,open('scratch/noenkei.json','w'))
