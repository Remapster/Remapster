import json,re
def L(x1,y1,x2,y2): return (x1,y1,x2,y2)
G={
'entrance-stairs':{
 'stairs.entrance-north':[L(x,1178,x,1190) for x in range(550,576,5)],
 'stairs.entrance-west':[L(538,y,550,y) for y in range(1190,1241,5)],
 'stairs.entrance-south':[L(x,1242,x,1254) for x in range(553,574,5)]},
'stairs-down':{
 'stairs.down-east':[L(x,1114,x,1126) for x in range(834,859,4)],
 'stairs.down-south':[L(858,y,870,y) for y in range(1126,1151,4)]},
'round-chamber':{
 'stairs.round-ne':[L(1045,1184,1056,1195),L(1042,1187,1053,1198)],
 'stairs.round-sw':[L(1003,1248,992,1237),L(1006,1245,995,1234)],
 'stairs.round-se':[L(1056,1237,1045,1248),L(1053,1234,1042,1245)]},
'southeast-chamber':{'stairs.southeast-ne':[L(1301,1248,1312,1259),L(1298,1251,1309,1262)]},
'twin-basin-chamber':{'stairs.twin-sw':[L(1259,928,1248,917),L(1262,925,1251,914)]}}
s=open('out/decor.svg').read()
for g,f in G.items():
    t=''.join('<g id="%s" data-layer="stairs">\n%s</g>\n'%(i,''.join('<line id="%s-%d" data-layer="stairs" class="rm-s-stair" x1="%d" y1="%d" x2="%d" y2="%d"/>\n'%((i,n+1)+l) for n,l in enumerate(ls))) for i,ls in f.items())
    s,n=re.subn(r'(<g id="%s" data-name="[^"]*">\n).*?(</g>\n(?=<g id="[^"]*" data-name|</svg>))'%g,lambda m:m[1]+t+m[2],s,flags=re.S); assert n==1
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json')); e=d['labels'][0]
e['anchor']['map']=[640,1248]; e['arrow']={'angle':0.0,'gap':40,'length':80}
e['label']['offset']=[34,108]
e['note']="exits: West Ronfaure (z4n2). gamemap: printed at (674, 1377). The arrow starts where the drawn way fades out and points east, as on the game map"
json.dump(d,open('out/labels.json','w'),indent=2)
