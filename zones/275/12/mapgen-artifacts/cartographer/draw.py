import re
src=re.sub(r'<g .*</g>\s*','',open('drawing.svg').read(),flags=re.S)
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def d(p,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if close else '')
# outer walls, piece by piece, joined end to end
nw1=P("805,851 823,833 841,833 859,851 933,851 951,833 969,833 987,851 1069,851")
ne=P("1069,854 1069,841 1101,841 1114,850 1126,850 1139,841 1171,841 1171,873 1162,886 1162,898 1171,911 1171,943 1139,943 1126,934 1114,934 1101,943 1069,943 1069,911 1078,898 1078,886 1069,873 1069,866")
nw2=P("1069,869 987,869 969,887 969,961 987,979 987,997 969,1015 951,1015 933,997 859,997 841,1015 841,1097")
sn=P("838,1097 858,1097 877,1110 891,1110 891,1142 900,1142 900,1110 915,1110 934,1097 979,1097 979,1110")
se1=P("979,1107 1015,1107 1015,1043 1061,1043 1079,1025 1097,1025 1115,1043 1189,1043 1207,1025 1225,1025 1243,1043 1243,1061 1225,1079 1225,1153 1243,1171 1243,1189 1225,1207")
se2=P("1207,1207 1189,1189 1115,1189 1097,1207 1079,1207 1061,1189 1061,1171 1079,1153 1079,1079 1061,1061 1033,1061 1033,1125 979,1125")
s2=P("979,1122 979,1129 970,1142 970,1154 979,1167 979,1199 966,1199")
s3=P("954,1199 934,1199 915,1186 900,1186 900,1154 891,1154 891,1186 877,1186 858,1199 813,1199 813,1186")
s4=P("813,1174 813,1167 822,1154 822,1142 813,1129 813,1097 826,1097")
nw3=P("823,1097 823,1015 805,997 805,979 823,961 823,887 805,869")
i1=P("859,869 933,869 951,887 951,961 933,979 859,979 841,961 841,887")
i2=[(x+256,y+192) for x,y in i1]
W=lambda i,p,c=False:f'<path id="{i}" data-layer="walls" class="rm-s-wall_built" d="{d(p,c)}"/>'
F=lambda i,l,s:f'<path id="{i}" data-layer="{l}" class="rm-f-floor_built" d="{s}"/>'
R=lambda p:d(p[::-1],True)
def ctx(i,x0,y0,x1,y1): return F(i,'context',d([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],True)).replace(' class',' data-covered="no" class')
g={
('northwest-chambers','Northwest Chambers'):[F('floor-1','floor-L0',d(nw1+nw2+nw3,True)+' '+R(i1)),ctx('floor-5',765,851,805,869),
  W('wall-t713c0',nw1),W('wall-ta9ec9',i1,True),W('wall-t31f63',nw2),W('wall-t24be8',nw3)],
('northeast-hall','Northeast Hall'):[F('floor-2','floor-L0',d(ne,True)),W('wall-t7a399',ne)],
('south-hall','South Hall'):[F('floor-3','floor-L0',d(sn+s2[:-1]+P('969,1199 969,1207 951,1207 951,1199')+s3[1:-1]+P('813,1189 805,1189 805,1171 813,1171')+s4[1:],True)),ctx('floor-6',765,1171,805,1189),ctx('floor-7',951,1207,969,1247),
  W('wall-ta20fa',sn),W('wall-t21dde',s2),W('wall-t14048',s3),W('wall-t613ff',s4),W('wall-1',P('951,1199 951,1207')),W('wall-2',P('969,1199 969,1207')),W('wall-3',P('813,1171 805,1171')),W('wall-4',P('813,1189 805,1189'))],
('southeast-chambers','Southeast Chambers'):[F('floor-4','floor-L0',d(se1+se2,True)+' '+R(i2)),ctx('floor-8',1207,1207,1225,1247),
  W('wall-t6f6c1',se1),W('wall-taba87',i2,True),W('wall-t6cfa8',se2)]}
b=''.join(f'<g id="{a}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n' for (a,n),e in g.items())
open('out/drawing.svg','w').write(src.replace('</svg>',b+'</svg>'))
