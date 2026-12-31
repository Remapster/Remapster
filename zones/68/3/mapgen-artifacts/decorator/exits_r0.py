import json
p='out/labels.json'; d=json.load(open(p))
R='feedback: exit-arrows-along-roads'
S={
'z1wc':((924,798),0,48,None,'gamemap: printed once for three exits at (1090-1480, 785-905); E-05: the text is on exit.zone_line:z1wg, this entry has the arrow only. Arrow after '+R),
'z1wi':((940,991),180,36,None,'gamemap: printed once for three exits at (1090-1480, 785-905); E-05: the text is on exit.zone_line:z1wg, this entry has the arrow only. Arrow after '+R),
'z1wg':((1240,992),0,60,(1267,859),'gamemap: printed at (1090-1480, 785-905); one name for three exits, as there; on one line, so that it stands between two grid lines. It keeps its place; the arrow after '+R),
'z1wo':((673,804),270,34,(673,730),'exits.json: Halvung; the game map draws this way without a name or an arrow. Moved above the arrow after '+R)}
for l in d['labels']:
    a,ang,n,t,note=S[l['id'].split(':')[1]]
    l['anchor']['map']=list(a); l['arrow']=dict(angle=ang,gap=2,length=n); l['note']=note
    if t: l['label'].update(offset=[t[0]-a[0],t[1]-a[1]],align='center')
    else: l['label'].update(offset=[0,0])
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
