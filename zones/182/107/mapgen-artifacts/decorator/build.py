import json
st=json.load(open('style/stencils.json'))
o=[]
o.append('<path id="water.pond" class="rm-f-pond" data-layer="water" d="M1258,995 L1310,995 L1321,1006 L1321,1058 L1310,1069 L1258,1069 L1247,1058 L1247,1006 Z"/>')
def stair(i,segs): o.append(f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="'+' '.join('M%g,%g L%g,%g'%s for s in segs)+'"/>')
stair('stairs.north',[(x,700,x,724) for x in range(1101,1214,5)])
stair('stairs.south',[(x,1340,x,1364) for x in range(973,1086,5)])
stair('stairs.west',[(785,1093,785,1108),(790,1087,790,1108)]+[(x,1084,x,1108) for x in range(795,829,5)])
stair('stairs.south-west',[(760,1425,784,1425),(760,1430,784,1430),(767,1435,784,1435),(772,1440,784,1440)])
o.append('<path id="fountain.statue" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M1273,1021 L1277,1021 L1279,1014 L1281,1025 L1287,1025 L1289,1014 L1291,1021 L1295,1021 L1295,1043 L1291,1043 L1289,1050 L1287,1039 L1281,1039 L1279,1050 L1277,1043 L1273,1043 Z"/>')
for n,x,y,a,b in [('nw',1241,989,1,1),('ne',1327,989,-1,1),('se',1327,1075,-1,-1),('sw',1241,1075,1,-1)]:
    o.append(f'<path id="fountain.brace-{n}" class="rm-s-decoration" data-layer="landmarks" d="M{x},{y} L{x+16*a},{y+16*b}"/>')
    o.append(f'<path id="fountain.pillar-{n}" class="rm-f-paper rm-s-decoration" data-layer="landmarks" d="M{x},{y-5} L{x+5},{y} L{x},{y+5} L{x-5},{y} Z"/>')
for n,x,y in [('g6',964,776),('i7',1092,904),('g8',964,1032),('j10',1220,1288)]:
    o.append(f'<rect id="pillar.{n}" class="rm-f-paper rm-s-decoration" data-layer="landmarks" x="{x-5}" y="{y-5}" width="10" height="10"/>')
T=[('tree',952,755,.95),('bush-3',914,774,1),
('tree',1397,1057,1.05),('bush-3',1362,1077,1),('bush-3',1380,1098,.92),
('bush-3',1292,1098,.92),
('tree',1040,1183,.95),('tree',1077,1208,.92),
('tree',932,1077,.95),('bush-3',953,1096,.92),
('tree',1092,1138,.92),
('tree',1170,1314,.95)]
for k,(s,x,y,f) in enumerate(T,1):
    w,h=st[s]['size_px'];a,b=st[s]['anchor_px']
    o.append(f'<use id="plant.{k}" data-layer="decorations" href="#rm-{s}" x="{x-a*f:.1f}" y="{y-b*f:.1f}" width="{w*f:.1f}" height="{h*f:.1f}"/>')
t=open('decor.svg').read()
i=t.index('<g id="arena"');j=t.index('>',i)+1
open('out/decor.svg','w').write(t[:j]+'\n'+'\n'.join(o)+'\n</g>\n</svg>\n')
