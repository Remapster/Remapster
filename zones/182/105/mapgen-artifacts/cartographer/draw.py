import re
W=[ # area, id, natural, points
('nw-platform','wall-t297ac',0,'587,734 587,657 506,657 509,646 516,640 519,631 690,631 690,593 766,593 766,631 869,631'),
('nw-platform','wall-t2d7c4',0,'587,913 587,810 549,810 549,734 587,734'),
('nw-platform','wall-t795f8',0,'613,913 664,913 679,911 693,907 707,900 718,890 728,879 735,865 739,851 741,836 741,826 746,809 754,799 766,790 779,785 818,785'),
('nw-platform','wall-tc5c70',1,'818,785 830,782 834,775 843,770 846,759 856,746 859,740 866,733 869,727'),
('nw-platform','wall-t208ac',0,'869,727 869,657'),
('north-walkway','wall-t30f2d',0,'869,631 1099,631'),
('north-walkway','wall-t87724',0,'869,657 1099,657'),
('ne-platform','wall-tcf69c',0,'1099,631 1099,586 1102,560 1105,551 1112,537 1122,526 1133,516 1147,509 1160,504 1173,503 1321,503 1320,516 1322,522 1320,529 1253,529 1253,657'),
('ne-platform','wall-t2e288',0,'1099,657 1227,657'),
('east-walkway','wall-ted9cc',0,'1253,657 1253,887'),
('east-walkway','wall-tc4cb7',0,'1227,657 1227,887'),
('se-platform','wall-tf239b',0,'1253,887 1253,996'),
('se-platform','wall-td67c9',1,'1253,996 1250,1004 1251,1010 1246,1028 1248,1034 1246,1041 1250,1050 1253,1067'),
('se-platform','wall-t52780',0,'1253,1067 1253,1143 1358,1143 1357,1158 1351,1163 1349,1169 1144,1169'),
('se-platform','wall-t29e97',1,'1144,1169 1131,1167 1112,1162 1099,1162 1087,1166 1073,1169'),
('se-platform','wall-tbdf87',0,'1073,1169 971,1169'),
('se-platform','wall-t8c195',0,'1227,887 1099,887 1099,975 1095,990 1086,1001 1074,1010 1061,1015 872,1015 870,1024 866,1028 868,1034 866,1041 971,1041 971,1143'),
('south-walkway','wall-t5e061',0,'971,1143 741,1143'),
('south-walkway','wall-t11a67',0,'971,1169 741,1169'),
('sw-platform','wall-ted00d',0,'741,1169 741,1271 846,1271 845,1285 841,1291 837,1297 645,1297'),
('sw-platform','wall-t5b928',1,'645,1297 638,1294 625,1284 614,1274 600,1271 597,1262 589,1256 587,1247'),
('sw-platform','wall-tf9d27',0,'587,1247 587,1143'),
('sw-platform','wall-t7d7d3',0,'741,1143 613,1143'),
('west-walkway','wall-t96410',0,'587,1143 587,913'),
('west-walkway','wall-t5bae8',0,'613,1143 613,913')]
P={i:p.split() for _,i,_,p in W}
def ring(order):
  o=[]
  for i,rev in order:
    q=P[i][::-1] if rev else P[i]
    assert not o or o[-1]==q[0],(i,o[-1],q[0])
    o+=q if not o else q[1:]
  assert o[0]==o[-1]; return 'M'+' L'.join(o[:-1])+' Z'
outer=ring([('wall-t297ac',0),('wall-t30f2d',0),('wall-tcf69c',0),('wall-ted9cc',0),('wall-tf239b',0),('wall-td67c9',0),('wall-t52780',0),('wall-t29e97',0),('wall-tbdf87',0),('wall-t11a67',0),('wall-ted00d',0),('wall-t5b928',0),('wall-tf9d27',0),('wall-t96410',0),('wall-t2d7c4',0)])
inner=ring([('wall-t795f8',0),('wall-tc5c70',0),('wall-t208ac',0),('wall-t87724',0),('wall-t2e288',0),('wall-tc4cb7',0),('wall-t8c195',0),('wall-t5e061',0),('wall-t7d7d3',0),('wall-t5bae8',0)])
S=[]
s=re.sub(r'(?s)</defs>.*','</defs>\n</svg>\n',open('drawing.svg').read())
names=[('arena-floor','Floor of the arena'),('nw-platform','North-west platform'),('north-walkway','North walkway'),('ne-platform','North-east platform'),('east-walkway','East walkway'),('se-platform','South-east platform'),('south-walkway','South walkway'),('sw-platform','South-west platform'),('west-walkway','West walkway')]
b=''
for g,n in names:
  b+=f'<g id="{g}" data-name="{n}">\n'
  if g=='arena-floor':
    b+=f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{outer} {inner}"/>\n'
    for i,d in S:b+=f'<path id="floor-{i}" class="rm-f-floor_field" data-layer="floor-L0" d="{d}"/>\n'
  for a,i,n_,p in W:
    if a==g:b+=f'<polyline id="{i}" class="{"rm-s-wall" if n_ else "rm-s-wall_built"}" data-layer="walls" points="{p}"/>\n'
  b+='</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',b+'</svg>'))
