W=[
('wall-t5de63',"931,562 929,626 940,662 946,712 941,760 938,804 920,824 880,844 838,862 818,884 814,914"),
('wall-tc1b7c',"814,914 776,950 771,1000 768,1046 772,1096 774,1124 788,1158 786,1190"),
('wall-1',"786,1190 772,1240 766,1284 774,1318 792,1345 824,1364 846,1394 884,1411 930,1424 974,1450 1040,1449 1126,1452 1164,1444 1196,1414 1230,1374 1272,1338 1296,1292 1300,1230 1302,1180"),
('wall-tf8c81',"1302,1180 1322,1140 1326,1092 1324,1046 1312,1010 1304,950"),
('wall-t656a9',"1304,950 1276,922 1230,894 1166,872 1140,846 1124,812 1114,776 1113,690 1118,640 1122,562")]
pts=[]
for _,p in W:
    p=p.split(); pts+=p if not pts else p[1:]
o=['<g id="arena" data-name="Arena">',
'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="M%s Z"/>'%' L'.join(pts),
'<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="M931,562 L932,528 L938,482 L1126,482 L1125,520 L1122,562 Z"/>']
o+=['<path id="%s" class="rm-s-wall" data-layer="walls" d="M%s"/>'%(i,' L'.join(p.split())) for i,p in W]
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(o)+'\n</g>\n</svg>'))
