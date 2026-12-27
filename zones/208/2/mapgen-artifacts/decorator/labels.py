import json
p='out/labels.json'
d=json.load(open(p))
for l in d['labels']:
    if l['id'].endswith('z5s2'):
        l['label'].update(text='Eastern\nAltepa Desert',offset=[78,-81],align='left',valign='middle')
        l['arrow'].update(gap=80,length=52)
        l['note']='gamemap: printed at (1525, 895), beside the arrow, on two lines; exits.json has the same name'
    else:
        l['label'].update(text='Western\nAltepa Desert',offset=[0,126],align='center',valign='top')
        l['arrow'].update(gap=56,length=52)
        l['note']='exits: the game map does not draw this exit; broken like Eastern Altepa Desert to stay between two grid lines'
json.dump(d,open(p,'w'),indent=2)
