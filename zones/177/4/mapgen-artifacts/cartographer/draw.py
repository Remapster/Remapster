import re
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def d(p,z=False): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
cells=[864,928,992,1056]
def cell(c):
    r=[(6,1167),(6,1172),(9,1174),(9,1180),(17,1180),(19,1190),(17,1199),(9,1199),(9,1206)]
    return [(c+x,y) for x,y in r]+[(c,1209)]+[(c-x,y) for x,y in reversed(r)]
hallW=P("882,1047 868,1041 854,1030 850,1018 830,1018 812,1013 796,1005 782,988 775,969 775,951 781,933 796,916 812,906 830,903 850,903 855,889 872,877 896,870 920,877 937,889 942,903 962,904 978,904")
northO=P("978,904 992,888 1008,881 1124,881 1142,889 1157,902 1167,924 1167,961")
ovalNE=P("1167,961 1179,972 1190,986 1194,1004 1197,1015")
rampO=P("1197,1015 1216,1015 1216,1005 1230,1004 1252,999 1272,1004 1298,1024 1305,1044 1300,1070 1300,1102 1305,1124 1300,1145 1279,1170 1262,1177 1240,1173 1216,1171")
rampI=P("1216,1133 1231,1133 1255,1126 1261,1101 1261,1073 1255,1050 1230,1043 1216,1043 1216,1033 1197,1033")
ovalSE=P("1197,1033 1194,1044 1190,1062 1179,1076 1167,1086")
southE=P("1167,1086 1167,1124 1157,1143 1143,1158 1124,1167 1062,1167")
chamber=P("832,1167 820,1180 783,1180 766,1163 763,1152 766,1141 783,1124 820,1124 832,1137")
southW=P("832,1137 868,1137 882,1122 882,1047")
isl_hall=P("1000,922 1011,933 1017,951 1017,969 1010,988 996,1005 980,1013 962,1018 942,1018 938,1030 924,1041 911,1047")
isl_south=P("911,1047 911,1122 924,1137 1122,1137 1137,1122 1137,1086")
isl_oval=P("1137,1086 1125,1076 1114,1062 1110,1042 1105,1030 1105,1018 1110,1006 1114,986 1125,972 1137,961")
isl_north=P("1137,961 1137,926 1122,911 1012,911 1000,922")
piers=[[(c1-6,1167),(c0+6,1167)] for c1,c0 in ((1056,992),(992,928),(928,864))]
last=P("858,1167 832,1167")
outer=hallW+northO[1:]+ovalNE[1:]+rampO[1:]+rampI+ovalSE[1:]+southE[1:]
for c in reversed(cells): outer+=cell(c)
outer+=chamber+southW[1:-1]
inner=isl_hall+isl_south[1:]+isl_oval[1:]+isl_north[1:-1]
area=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
assert area(outer)*area(inner)<0,(area(outer),area(inner))
W=lambda i,p:'  <path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'%(i,d(p))
F='  <path id="%s" class="rm-f-floor_built" data-layer="%s" d="%s"/>'
G=[('palace-floor','Palace floor',[F%('floor-1','floor-L0',d(outer,True)+' '+d(inner,True))]),
('main-hall','Main hall',[W('wall-1',hallW),W('wall-2',isl_hall)]),
('north-corridor','North corridor',[W('wall-3',northO),W('wall-4',isl_north)]),
('oval-room','Oval room',[W('wall-5',ovalNE),W('wall-6',ovalSE),W('wall-7',isl_oval),W('wall-18',P('1137,961 1146,961')),W('wall-19',P('1158,961 1167,961')),W('wall-20',P('1137,1086 1146,1086')),W('wall-21',P('1158,1086 1167,1086'))]),
('south-corridor','South corridor',[W('wall-t0db7e',isl_south),W('wall-8',southE),*[W('wall-%d'%(9+i),p) for i,p in enumerate(piers)],W('wall-12',last),W('wall-13',southW)]),
('west-chamber','West chamber',[W('wall-t20702',[(832,1161)]+chamber+[(832,1143)])]),
('cells','Cells',[W('wall-%d'%(14+i),cell(c)) for i,c in enumerate(cells)]),
('ramp','Ramp',[W('wall-t4b8c0',rampO),W('wall-t9bcbe',rampI),F%('floor-2','context',d(P("1216,1133 1216,1171 1180,1171 1180,1133"),True))])]
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'+'\n'.join('<g id="%s" data-name="%s">\n%s\n</g>'%(a,b,'\n'.join(c)) for a,b,c in G)+'\n</svg>\n'
open('out/drawing.svg','w').write(s)
