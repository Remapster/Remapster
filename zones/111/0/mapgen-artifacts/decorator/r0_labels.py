import json,math
p='out/labels.json';o=json.load(open(p))
# tower middle, label middle, arrow tip
T={'z33i':((752,912),(590,912),(668,912)),
'z33c':((1104,912),(1140,744),(1137,778)),
'z33g':((1008,1072),(976,780),(955,816)),
'z33e':((880,1200),(884,1402),(883,1370)),
'z338':((1232,1040),(1306,1314),(1288,1281)),
'z33a':((1072,1296),(1204,1384),(1146,1348))}
G={'z33a':21,'z33g':21,'z33c':21}
for l in o['labels']:
    k=l['id'].split(':')[-1]
    if k in T:
        a,c,t=T[k];dx,dy=t[0]-a[0],t[1]-a[1]
        l['anchor']={'map':list(a)}
        l['arrow']={'angle':round(math.degrees(math.atan2(dy,dx))%360,1),'gap':G.get(k,18),'length':round(math.hypot(dx,dy)-G.get(k,18)-8)}
        l['label'].update(offset=[c[0]-a[0],c[1]-a[1]],align='center',valign='middle');l.pop('leader',None)
        l['note']="exits.json: the name of the zone it leads to; not printed on the game map. Placed and arrowed after feedback psoxja-one-arrow"
    if l['id']=='water.sea-of-shumeyo':
        l['type']='sea';l['anchor']={'map':[1645,992]}
        l['note']="gamemap: printed at (1645, 1003), on three lines; 11 px higher so that no grid line runs through a word (regeneration ticket, #350)"
json.dump(o,open(p,'w'),indent=1,ensure_ascii=False)
