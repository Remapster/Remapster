import json,re
p='out/decor.svg'; s=open('decor.svg').read()
st=json.load(open('style/stencils.json'))
P="M813,1186 L816,1184 L822,1181 L823,1174 L819,1162 L810,1159 L801,1161 L790,1169 L786,1178 L787,1184 L808,1191 L802,1203 L804,1210 L809,1211 L815,1210 L819,1203 L817,1194 Z"
d=[f'<path id="pond.garidav" data-layer="water" class="rm-f-pond" d="{P}"/>',
   f'<path id="pond.garidav.edge" data-layer="water" class="rm-s-water_edge" d="{P}"/>']
def use(i,n,x,y,k=1,m=False,l='decorations'):
    a=st[n]['anchor_px'];w=st[n]['size_px']
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    d.append(f'<use id="{i}" data-layer="{l}" href="#rm-{n}" x="{x-a[0]*k:g}" y="{y-a[1]*k:g}" width="{w[0]*k:g}" height="{w[1]*k:g}"{t}/>')
for j,(x,y,k,m) in enumerate([(782,1146,1,0),(757,1168,1.05,1),(759,1206,.95,0),(853,1217,.95,1)],1): use(f'palm.{j}','palm',x,y,k,m)
use('outpost.tent','hut',744,1236,1,False,'landmarks')
use('boulder.1','rock',848,753); use('boulder.2','rock',928,1317,.92,True)
fl=[]
def v(xs,a,b): fl.extend(f'M{x},{a} L{x},{b}' for x in xs)
def h(ys,a,b): fl.extend(f'M{a},{y} L{b},{y}' for y in ys)
v((923,927),811,821);h((827,831),907,917);h((834,838),907,917);v((897,901),843,853)
v((1339,1343),907,916);h((923,927),1323,1333)
h((1050,1054),1003,1013);v((986,990),1067,1076)
h((1217,1221),939,949);v((955,959),1228,1237)
c=[f'<path id="stair.{i}" data-layer="stairs" class="rm-s-stair" d="{x}"/>' for i,x in enumerate(fl,1)]
s=s.replace('data-name="Eastern Altepa Desert">\n','data-name="Eastern Altepa Desert">\n'+'\n'.join(d)+'\n')
s=s.replace('data-name="Sunken courts">\n','data-name="Sunken courts">\n'+'\n'.join(c)+'\n')
open(p,'w').write(s)
L=json.load(open('scratch/labels.start.json'))
def ex(z,start,ang,ln,x,y,al,text=None,wrap=None,why=''):
    for e in L['labels']:
        if e['id'].endswith(z):
            e['anchor']['map']=list(start); e['arrow']={'angle':ang,'gap':0,'length':ln}
            o=e['label'];o['offset']=[x-start[0],y-start[1]];o['align']=al;o['valign']='middle'
            if text:o['text']=text
            if wrap:o['wrap']=wrap
            e['note']+='; '+why
G='gamemap: printed at '
ex('z362',(1157,726),264,84,1200,512,'center',text='Western\nAltepa Desert',wrap=320,why=G+'(1220, 515)')
ex('z364',(646,1090),160,84,545,1152,'right',text='Western\nAltepa Desert',wrap=320,why=G+'(380, 1155)')
ex('z360',(1402,1105),5,84,1500,1118,'left',wrap=400,why='beside the arrow at the end of the drawn tunnel')
ex('z366',(1276,838),270,66,1365,730,'center',wrap=400,why='above the arrow at the end of the drawn tunnel')
ex('z368',(943,1303),92,84,935,1420,'center',wrap=400,why='below the arrow at the end of the drawn tunnel')
ex('z36a',(1080,1071),325,52,1042,1008-2.5,'center',wrap=400,why='above the arrow, clear of the sand pits')
ex('z36c',(1037,1136),110,52,1048,1167.5,'left',text='Cloister of\nTremors',wrap=320,why='beside the arrow, wrapped to stay inside the cliffs')
L['labels']+=[
 {"id":"place.oasis","type":"region","anchor":{"map":[805,1160]},"label":{"text":"The Oasis\nof Garidav","offset":[95,-32],"align":"center","valign":"middle"},
  "note":"gamemap: printed at (1345, 1443) with a long leader, which would cross the south exit, a boulder and the cliff; wrapped beside the oasis, one type smaller, no leader"},
 {"id":"building.outpost","type":"building","anchor":{"map":[734,1230]},"label":{"text":"Outpost","offset":[-106,32],"align":"right","valign":"middle"},
  "leader":{"points":[[-84,32]],"shape":"elbow","start":"none"},
  "note":"gamemap: printed at (507, 1325); raised so that its leader crosses the cliff once and does not run along it"}]
json.dump(L,open('out/labels.json','w'),indent=1)
