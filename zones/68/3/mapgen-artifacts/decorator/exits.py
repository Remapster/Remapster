import json
p='out/labels.json'; d=json.load(open(p))
S={'z1wc':((971,760),61,2,80,'',(0,15),'left','gamemap: printed once for three exits at (1090-1480, 785-905); E-05: the text is on exit.zone_line:z1wg, this entry has the arrow only'),
'z1wi':((976,949),-22,2,62,'',(90,-28),'left','gamemap: printed once for three exits at (1090-1480, 785-905); E-05: the text is on exit.zone_line:z1wg, this entry has the arrow only. The game map points it west, but there is no room for a label there'),
'z1wg':((1247,924),270,2,26,'Wajaom Woodlands',(20,-65),'center','gamemap: printed at (1090-1480, 785-905); one name for three exits, as there; on one line, so that it stands between two grid lines and above the end of the road'),
'z1wo':((606,800),180,8,70,'Halvung',(-100,0),'right','exits.json: Halvung; the game map draws this way without a name or an arrow')}
for l in d['labels']:
    a,ang,g,n,t,o,al,note=S[l['id'].split(':')[1]]
    l['anchor']['map']=list(a); l['arrow']=dict(angle=ang,gap=g,length=n)
    l['label'].update(text=t,offset=list(o),align=al,valign='middle',wrap=500); l['note']=note
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
