import re,json
p='out/decor.svg';s=open(p).read()
s=re.sub(r'<path id="outpost\.house"[^>]*/>','@@',s)
tower='''<path id="outpost.tower" data-layer="landmarks" class="rm-f-paper" data-name="Yagudo tower" d="M658,674 L662,672 L672,679 L672,682 L662,688 L658,686 Z"/>
<circle id="outpost.tower.top" data-layer="landmarks" class="rm-s-detail" cx="664" cy="680" r="3"/>'''
s=s.replace('@@',tower)
huts=[(640,640),(606,670),(638,704),(673,702),(630,1202),(814,1028),(918,1294),(1024,960),(1045,901),(1136,1224),(1150,1090),(1315,930),(1398,945),(1434,1074),(1464,1006)]
tw=[(709,1308),(757,1125),(870,1065),(923,901),(1038,1207),(1043,1396),(1088,1088),(1173,1361),(1206,973),(1396,1048),(1534,511),(1469,1036),(1468,1076)]
g=['<g id="yagudo-posts" data-name="Yagudo platforms and watchtowers">']
for i,(x,y) in enumerate(huts,1):g.append(f'<circle id="yagudo.hut.{i}" data-layer="landmarks" class="rm-f-paper rm-s-detail" cx="{x}" cy="{y}" r="5"/>')
for i,(x,y) in enumerate(tw,1):g.append(f'<circle id="yagudo.tower.{i}" data-layer="landmarks" class="rm-f-paper rm-s-detail" cx="{x}" cy="{y}" r="3"/>')
s=s.replace('</svg>','\n'.join(g)+'\n</g>\n</svg>')
open(p,'w').write(s)
p='out/labels.json';d=json.load(open(p))
L=[l for l in d['labels'] if l['id'] not in('place.outpost','exit.zone_line:z2p6')]
B={l['id']:l for l in L}
g=B['region.galesmouth'];g['label']['offset']=[83,-10]
g['note']='gamemap: printed at (1014, 1072); the game map spaces its letters over the canyon; 83 px east of the middle, still within the printed name, clear of the ledges and the new cliff ramps'
def ex(k,at,ang,ln,off,al,va,text=None,note=''):
    l=B['exit.zone_line:'+k];l['anchor']={'map':at};l['arrow']={'angle':ang,'gap':0,'length':ln}
    l['label'].update(offset=off,align=al,valign=va,wrap=400)
    if text:l['label']['text']=text
    l['note']=l['note'].split(';')[0]+'; '+note
F='Fort Karugo-\nNarugo [S]'
ex('z2p8',[512,436],270,76,[-105,-52],'right','middle','Sauromugue\nChampaign [S]','gamemap: printed at (290, 446), left of its arrow; the arrow starts where the drawn road ends')
ex('z2pa',[1546,1056],0,76,[96,0],'left','middle',None,'on one line, in one grid row; the arrow starts where the covered way ends')
ex('z2p2',[366,1392],135,76,[-70,144],'center','middle',F,'the arrow starts where the drawn way ends; broken at its hyphen to fit one grid row')
ex('z2p0',[1296,1548],90,44,[0,116],'center','middle',F,'the arrow starts where the covered way ends; broken at its hyphen to fit one grid row')
ex('z2p4',[328,1006],180,76,[-20,-110],'right','middle',F,'one name for the ways at C-7 and C-8, between their arrows; this arrow is that of C-8')
n=json.loads(json.dumps(B['exit.zone_line:z2p4']));n['id']='exit.zone_line:z2p6';n['anchor']={'map':[336,814]};n['label'].update(text='',offset=[-20,82])
n['note']='exits.json: the arrow of the way at C-7 (z2p6); its name is that of exit.zone_line:z2p4'
L.append(n);d['labels']=L
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
