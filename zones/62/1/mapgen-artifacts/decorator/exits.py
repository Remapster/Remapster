import json
p='out/labels.json'; d=json.load(open(p))
# id: anchor, angle, length, text centre-line y, x, align, wrap, note
S={
'z1q0':((1222,1696),0,84,1675,1340,'left',240,'printed at (1227-1525, 1540-1665); one row lower, beside its arrow, clear of the grid line y=1600'),
'z1q4':((1860,687),0,84,632,1976,'right',400,'printed at (1700-1932, 512-636); on one line, as two lines do not fit between the grid line y=576 and the road'),
'z1q8':((1103,865),270,42,806,1035,'right',400,'printed at (760-997, 770-895); on one line, between the grid lines. One name for z1q8 and z1qa (E-05); this arrow is that of z1qa, that of z1q8 is arrow-z1q8 in decor.svg'),
'z1qc':((820,1116),270,72,1030,838,'left',240,'printed at (760-997, 770-895) once for four exits; here beside its own arrow'),
'z1qe':((702,944),0,84,906,818,'left',240,'printed at (760-997, 770-895) once for four exits; here beside its own arrow'),
'z1qg':((447,1372),270,84,1282,425,'right',240,'printed at (172-410, 1215-1340)'),
'z1q2':((1000,1821),0,84,1806,1120,'left',240,None)}
for l in d['labels']:
    a,ang,ln,y,x,al,w,n=S[l['id'].split(':')[1]]
    l['anchor']['map']=list(a); l['arrow']={'angle':float(ang),'gap':12,'length':ln}
    l['label'].update(align=al,offset=[x-a[0],y-a[1]],valign='middle',wrap=w)
    l['note']='gamemap: '+n if n else 'exits: exits.json; the game map prints no name at this exit. The arrow follows the end of the drawn way'
json.dump(d,open(p,'w'),indent=1)
