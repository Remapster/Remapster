import re,json
D=open('drawing.svg').read()
g=lambda i:[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',re.search(r'id="%s"[^>]* d="([^"]+)"'%i,D).group(1))]
n=[];s=[]
for i in ['wall-t817e7','wall-14','wall-15','wall-tab178','wall-tb5779']: n+=g(i)
for i in ['wall-te0151','wall-16','wall-t4242b','wall-17']: s+=g(i)
d='M'+' L'.join('%d,%d'%p for p in n+s[::-1])+' Z'
S=open('out/decor.svg').read()
S=re.sub(r'<path[^>]*id="water\.canal"[^>]*/>\n?','',S)
canal=f'''<path id="water.canal" data-layer="water" class="rm-f-water" d="{d}"/>
<path id="canal.tub-north" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="M1038,1048 L1049,1048 L1049,1052 L1038,1052 Z"/>
<path id="canal.tub-south" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="M1038,1064 L1049,1064 L1049,1069 L1038,1069 Z"/>
<path id="canal.engine" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1062,1045 L1067,1046 L1072,1050 L1072,1069 L1069,1072 L1062,1072 Z"/>
'''
S=S.replace('<g id="canal" data-name="Canal">\n','<g id="canal" data-name="Canal">\n'+canal)
T=["M990,1289 L1001,1286","M991,1293 L1007,1292","M991,1297 L1004,1300","M989,1300 L997,1304",
"M968,1308 L976,1306 L983,1309 L985,1316","M970,1313 L977,1311 L981,1314 L982,1318","M970,1318 L976,1318 L983,1320",
"M986,1319 L986,1327 L988,1333 L988,1340","M991,1319 L990,1326 L993,1333 L993,1341","M996,1319 L997,1327 L998,1334 L998,1340","M999,1314 L1003,1324 L1003,1337",
"M1001,1311 L1006,1318 L1011,1321","M1006,1307 L1007,1314 L1013,1318"]
st=''.join(f'<path id="stairs.waughroon-{k+1}" data-layer="stairs" class="rm-s-stair" d="{x}"/>\n' for k,x in enumerate(T))
h='<g id="waughroon-way" data-name="Way to Waughroon Shrine">\n'
S=re.sub(r'<path id="stairs\.waughroon[^>]*/>\n','',S)
S=re.sub(r'(<path id="canal\.[^>]*/>\n)+(?=.*?<path id="canal)','',S,flags=re.S) if S.count('canal.engine')>1 else S
S=S.replace(h,h+st)
open('out/decor.svg','w').write(S)
L=json.load(open('out/labels.json')); e=[x for x in L['labels'] if x['type']=='exit'][0]
e['arrow']={'angle':0.0,'gap':68,'length':60}
e['label'].update(offset=[158,0],valign='middle',wrap=400)
e['note']="exits: exits.json. One label for both ways out (z3z2 east, z3z4 south), 146 px apart (E-05); set beside the end of the east one and below the south one"
L['labels']=[e,{"id":"elevator","type":"door","anchor":{"map":[1118,990]},"label":{"text":"Elevator","offset":[0,-40],"align":"center","valign":"middle"},"leader":{"points":[],"shape":"straight","start":"dot"},"note":"brief: handed on as lift, door _3z5; the text is that of the style guide, E-10. The game map prints no name"}]
json.dump(L,open('out/labels.json','w'),indent=1)
