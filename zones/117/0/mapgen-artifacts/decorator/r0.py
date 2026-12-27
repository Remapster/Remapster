import json,re
p='out/labels.json';d=json.load(open(p));L={l['id']:l for l in d['labels']}
n="feedback: labels-as-before gives the place; "
def ex(i,a,o,w,ang,gap,ln,note):
    l=L['exit.zone_line:'+i];l['anchor']={'map':a};l['arrow']={'angle':ang,'gap':gap,'length':ln}
    b=l['label'];b.update(align='left',offset=o,valign='middle');b.pop('wrap',None)
    if w:b['wrap']=w
    l['note']=n+note
ex('z390',[993,1624],[-85,166],250,90,14,84,'gamemap: printed at (1056, 1789)')
ex('z396',[1381.3,1024.2],[187,-10],220,0,56,84,'gamemap: printed at (1684, 1005)')
ex('z392',[847,392],[-264,-136],220,270,24,72,'gamemap: printed at (642, 309)')
ex('z394',[1412.7,580.2],[132,-34],None,0,36,84,'exits: Maze of Shakhrami; the game map does not print it')
c=L['crag'];c['type']='region';c['anchor']={'map':[1186,764]}
c['label'].update(offset=[304,-80],align='left',valign='middle');c['leader']={'points':[[80,-80]],'shape':'elbow','start':'none'}
c['note']=n+'gamemap: printed at (1609, 677)'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
