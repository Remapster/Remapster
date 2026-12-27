import json
p='out/labels.json'; d=json.load(open(p)); L={l['id']:l for l in d['labels']}
FB="feedback: labels-balanced"
def s(i,anchor,off,align,note,text=None,type=None,pts=None,attach=None,arrow=None,rot=None):
    l=L[i]; l['anchor']={'map':anchor}; b=l['label']; b['offset']=off; b['align']=align; b['valign']='middle'
    if text is not None: b['text']=text; b.pop('wrap',None)
    if type: l['type']=type
    if arrow: l['arrow']=arrow
    if rot is not None: b['rotate']=rot
    if attach: l['leader']={'attach':attach,'points':pts,'shape':'straight','start':'dot'}
    l['note']=note
g=lambda src,xy,why='':f"{src}: printed at {xy}; {FB} gives the place{why}"
s('exit.zone_line:z6j2',[947.32,536.52],[0,-285.5],'center',f"exits: exits.json; gamemap: printed at (740, 352); {FB} gives the place, centred over the arrow",arrow={'angle':270.0,'gap':137,'length':70})
s('exit.zone_line:z6j0',[1048.84,1464.88],[0,323],'center',f"exits: exits.json; gamemap: printed at (1282, 1698); {FB} gives the place and the line break, centred under the arrow",text="Bastok\nMines",arrow={'angle':90.0,'gap':127,'length':84})
s('exit.residential:zmra',[1228.28,736.24],[312,70],'left',f"exits: exits.json; gamemap: printed at (1770, 772); {FB}: one name for both arrows, between them",arrow={'angle':0.0,'gap':14,'length':56})
L['exit.residential:zmrc']['label']['text']=""
L['exit.residential:zmrc']['note']=f"exits: exits.json; {FB}: no second name, exit.residential:zmra names both arrows"
s('shop.auction',[588,1049],[-276,-304],'right',g('gamemap','(270, 770)'),text="West\nAuction House",pts=[[-158,-304]],attach='right')
s('shop.brunhilde',[730,1330],[-365,-156],'right',g('gamemap','(465, 1795)'),text="Brunhilde the\nArmourer",pts=[[-230,-156]],attach='right')
s('shop.mjoll',[676,1385],[-315,-81],'right',g('gamemap','(266, 1258)'),text="Mjoll's\nGeneral Goods",pts=[[-81,-81]],attach='right')
s('shop.dragon',[784,1275],[0,413],'center',g('gamemap','(918, 1860)'),text="Dragon's Claws\nWeaponry Store",pts=[],attach='top')
s('shop.goldsmiths',[1039,1021],[260,363],'center',g('gamemap','(1568, 1477)',', on the open water'),text="Goldsmiths'\nGuild",type='building',pts=[[260,123]],attach='top')
s('shop.jewelry',[1213,1060],[378,-124],'left',g('gamemap','(1674, 1374)'),type='building',pts=[[124,-124]],attach='left')
s('place.firewater-circle',[812,1049],[-4,-52],'center',g('gamemap','(808, 995)',' over the upper rim of the fountain, one size larger; before N-03'),type='region')
s('place.galkan-bridge',[984,1436],[0,0],'center',g('gamemap','(1085, 1475)',' on the water west of the bridge, turned along it'),type='region',rot=90)
s('place.kulatz-bridge',[724,1226],[0,0],'center',g('gamemap','(546, 1197)',' turned along the bridge; it lies across a grid line'),type='door',rot=-45)
s('water.blackash-river',[1657,1451],[0,0],'center',g('gamemap','(1525, 1425)'),type='water_name')
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
