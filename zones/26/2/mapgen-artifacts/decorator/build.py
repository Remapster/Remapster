import json,re
p='out/decor.svg'; s=open(p).read()
def put(g,body):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>\n).*?(</g>)'%g,lambda m:m[1]+body+'\n'+m[2],s,flags=re.S); assert n==1
put('fishing-cave','''<path id="water.channel-west" data-layer="water" class="rm-f-water" d="M787,1141 L800,1141 L800,1163 L787,1163 Z"/>
<path id="water.channel-middle" data-layer="water" class="rm-f-water" d="M813,1141 L845,1141 L845,1163 L813,1163 Z"/>
<path id="water.pool" data-layer="water" class="rm-f-water" d="M859,1141 L869,1138 L873,1115 L885,1118 L895,1139 L910,1142 L934,1142 L934,1162 L910,1162 L895,1165 L886,1186 L873,1190 L868,1166 L859,1163 Z"/>''')
put('altar','''<path id="altar.table" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1080,1260 L1097,1260 L1097,1269 L1080,1269 Z"/>
<path id="altar.wall-west" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1074,1238 L1080,1238 L1080,1257 L1074,1257 Z"/>
<path id="altar.wall-east" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1097,1238 L1103,1238 L1103,1257 L1097,1257 Z"/>
'''+'\n'.join(f'<path id="altar.step-{i}" data-layer="stairs" class="rm-s-stair" d="M1080,{y} L1097,{y}"/>' for i,y in enumerate((1246,1250,1254),1)))
put('north-caves','<path id="caves.boulder" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1065,799 L1069,798 L1072,801 L1070,805 L1066,804 Z"/>')
open(p,'w').write(s)
def ex(i,a,ang,gap,t,off,al,z,note):
    return {"id":"exit.zone_line:"+i,"type":"exit","anchor":{"map":a},"arrow":{"angle":ang,"gap":gap,"length":84},"label":{"text":t,"offset":off,"align":al,"valign":"middle","wrap":320},"link":{"zone":z},"style":"label.exit.field","note":note}
L=[ex('z0q0',[1120,648],0,92,'Lufaise Meadows',[240,30],'left',24,'exits: z0q0 and z0q2 share it; gamemap: printed at (1470, 710) in two lines; one line here, so that no grid line runs through it'),
ex('z0q4',[933,634],180,84,'Misareaux Coast',[-243,44],'right',25,'exits: z0q4 and z0q6 share it; gamemap: printed at (570, 710) in two lines; one line here, so that no grid line runs through it'),
{"id":"place.breakaway-bridge","type":"place","anchor":{"map":[1088,1152]},"label":{"text":"Breakaway\nBridge","offset":[222,-128],"align":"left","valign":"middle"},"leader":{"points":[[116,-116]],"shape":"elbow","start":"dot"},"note":"gamemap: printed at (1415, 1040)"},
{"id":"place.altar-of-the-dawn","type":"place","anchor":{"map":[1088,1265]},"label":{"text":"Altar of the Dawn","offset":[212,115],"align":"left","valign":"middle"},"leader":{"points":[[115,115]],"shape":"elbow","start":"dot"},"note":"gamemap: printed at (1490, 1380)"}]
import sys
if 'two' in sys.argv:
    L+=[ex('z0q2',[1140,793],0,102,'',[230,0],'left',24,'exits: the second arrow of z0q0'),ex('z0q6',[962,793],180,90,'',[-230,0],'right',25,'exits: the second arrow of z0q4')]
json.dump({"units":"px","labels":L},open('out/labels.json','w'),indent=1)
