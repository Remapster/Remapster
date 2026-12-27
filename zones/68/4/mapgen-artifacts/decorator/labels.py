import json
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id'].endswith('z1w4'):
        l['arrow']={"angle":0.0,"gap":50,"length":84}
        l['label'].update(offset=[176,-18],align='left',valign='top')
        l['note']="gamemap: printed at (1460, 1156), on two lines, with a level arrow; its arrow and lines are followed, the text lies between the grid lines y 1088 and 1216"
    else:
        l['arrow']={"angle":90.0,"gap":50,"length":120}
        l['label'].update(offset=[0,212],align='center',valign='top')
        l['note']="gamemap: printed at (868, 1228), on two lines with the grid line y 1216 between them; moved about 40 px down to lie between two grid lines, the arrow longer to reach it"
json.dump(d,open(p,'w'),indent=2)
