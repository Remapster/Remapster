import json
f='out/labels.json';d=json.load(open(f))
# id: arrow start, angle, text point, align, note
S={'z7g2':((868,556),270,(926,512),'left','gamemap: printed at (1181, 516). On one line as printed, moved up 4 px to the middle of its row.'),
'z7g0':((1266,664),0,(1374,664),'left','exits: the game map prints this name once, by the north exit, and only an arrow here. The two exits lie over 160 px apart, so each has its name (E-05).'),
'z7g4':((970,1388),120,(915,1510),'left','exits: the game map prints one name for both south exits. They lie over 160 px apart, so each has its name (E-05).'),
'z7g6':((812,1428),90,(905,1564),'right','gamemap: printed at (951, 1565). Moved left, under its own arrow, as the other south exit has its own name.'),
'z7g8':((412,630),225,(330,534),'center','exits: the game map draws this way but prints no name or arrow.')}
for l in d['labels']:
    a,ang,t,al,n=S[l['id'].split(':')[1]]
    l['anchor']['map']=list(a); l['arrow']={'angle':ang,'gap':0,'length':84}
    l['label'].update(offset=[t[0]-a[0],t[1]-a[1]],align=al,valign='middle',wrap=480); l['note']=n
json.dump(d,open(f,'w'),indent=2)
