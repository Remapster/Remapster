import json,math
d=json.load(open('out/labels.json'));L={l['id'].replace('exit.zone_line:',''):l for l in d['labels']}
def ex(i,start,ang,ln,box=None,text=None,why=''):
    l=L[i]; ax,ay=start
    l['anchor']={'map':[ax,ay]}; l['arrow']={'angle':ang,'gap':0,'length':ln}
    if box: cx,cy=box; l['label'].update(offset=[cx-ax,cy-ay],align='center',valign='middle')
    if text is not None: l['label']['text']=text
    l['note']=l['note'].split('; ')[0]+('; '+why if why else '')
ex('z272',(946,1147),90,38,(886,1236),why='gamemap: printed at (905, 1282), one name for the three ways to Nashmau')
ex('z270',(964,1372),232,48,text='',why='shares the name of exit.zone_line:z272, as the game map prints it once')
ex('z274',(838,1290),300,20,text='',why='shares the name of exit.zone_line:z272, as the game map prints it once')
ex('z276',(1074,750),283,64,(1150,634),why='one name for both ways to the reef')
ex('z278',(1348,632),180,34,text='',why='shares the name of exit.zone_line:z276')
ex('z27i',(632,1136),171,226,(324,1242),why='no room on the land near its way')
ex('z27u',(521,1198),105,118,(350,1392),'Hazhalm Testing\nGrounds',why='no room on the land near its way')
ex('z27o',(604,1434),135,38,(438,1522),'Alzadaal\nUndersea Ruins',why='no room on the land near its way')
ex('z27k',(1284,1396),75,70,(1312,1538),'Alzadaal\nUndersea Ruins',why='no room on the land near its way')
L['region.azouph'].update(anchor={'map':[1090,512]},note='gamemap: printed at (1215, 632); moved up, as the exit label stands there')
L['water.marsh']['label']['offset']=[103,-6]
json.dump(d,open('out/labels.json','w'),indent=1)
