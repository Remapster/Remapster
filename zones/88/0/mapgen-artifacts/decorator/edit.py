import re,json
p='out/decor.svg'; t=open(p).read()
t=re.sub(r'<polygon id="outpost.hut"[^>]*/>\n','',t)
new='M1234,1101 L1258,1101 L1274,1098 L1286,1098 L1295,1104 L1301,1114 L1302,1130 L1304,1140 L1301,1158 L1303,1173 L1302,1189 L1290,1189 L1291,1174 L1288,1164 L1290,1150 L1293,1138 L1289,1126 L1290,1118 L1287,1111 L1280,1109 L1262,1109 L1250,1107 L1234,1107 Z'
t,n=re.subn(r'(<path id="road.bastok"[^>]* d=")[^"]*',lambda m:m[1]+new,t); assert n==1
def use(k,id,x,y,s,W,H,ax,ay,layer='landmarks'):
    f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    return f'<use id="{id}" data-layer="{layer}" href="#rm-{k}" x="{f(x-ax*s)}" y="{f(y-ay*s)}" width="{f(W*s)}" height="{f(H*s)}"/>\n'
tw=lambda i,x,y,s=1:use('tower','watchtower.'+i,x,y+3,s,30,34,15,32)
west='<path id="fort.west" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M536,1252 L542,1252 L547,1257 L547,1263 L542,1268 L536,1268 L531,1263 L531,1257 Z"/>\n'
west+='<path id="house.twin-towers" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M640,1082 L649,1082 L649,1093 L640,1093 Z"/>\n'
west+=tw('d8',513,1074)+tw('f9-west',731,1119,.95)
east=''.join(tw(*a) for a in [('f9-east',801,1129,.9),('g8',838,970),('g10',945,1272,.95),('h9',1022,1182),('i7',1125,923,.95),('i6',1154,771,.9),('i8',1182,1054,.95),('j9',1258,1118,.9)])
east+=use('hut','hut.beastmen',1337,411,.9,32,28,16,26)
east+='<path id="gate.bastok" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1281,1188 L1290,1188 L1290,1198 L1281,1198 Z M1302,1188 L1311,1188 L1311,1198 L1302,1198 Z"/>\n'
for g,s in (('west-lowland',west),('east-highland',east)):
    i=t.index(f'<g id="{g}"'); j=t.index('</g>',i); t=t[:j]+s+t[j:]
open(p,'w').write(t)
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='place.outpost']
for l in d['labels']:
    if l['id'].endswith('z2g0'):
        l['anchor']['map']=[1312,1227]; l['arrow'].update(gap=14,length=72); l['label'].update(offset=[0,124],wrap=480)
    if l['id'].endswith('z2g2'):
        l['anchor']['map']=[814,853]; l['arrow'].update(angle=270.0,gap=14,length=40); l['label'].update(align='center',offset=[-62,-80],valign='bottom')
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
