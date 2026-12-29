import re
def P(s): return [tuple(map(int,t.split(','))) for t in s.split()]
def d(*subs,close=False): return ' '.join('M'+' L'.join(f'{x},{y}' for x,y in P(s))+(' Z' if close else '') for s in subs)
def area(s): 
    p=P(s);return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
def floor(outer,*holes):
    o=area(outer)>0; hs=[h if (area(h)>0)!=o else ' '.join(reversed(h.split())) for h in holes]
    return d(outer,*hs,close=True)
out=[]
def grp(id,name,floors,walls,ctx=()):
    r=[f'<g id="{id}" data-name="{name}">']
    for i,f in enumerate(floors): r.append(f'<path id="floor-{id}{"-%d"%(i+1) if i else ""}" class="rm-f-floor_built" data-layer="floor-L0" d="{f}"/>')
    for i,f in ctx: r.append(f'<path id="context-{i}" class="rm-f-floor_built" data-layer="context" d="{f}"/>')
    for i,w,*c in walls: r.append(f'<path id="{i}" class="{c[0] if c else "rm-s-wall_built"}" data-layer="walls" d="{w}"/>')
    out.append('\n'.join(r+['</g>']))
pw='858,812 871,825 858,839 844,825'; pe='934,812 948,825 934,839 921,825'
hall=('808,756 813,756 813,733 819,733 819,726 887,726 887,719 905,719 905,726 973,726 973,733 979,733 979,796 973,796 966,803 966,860 955,860 '
 '979,884 979,911 903,911 903,916 889,916 889,911 813,911 813,884 837,860 826,860 826,803 819,796 813,796 813,772 808,772')
W='wall-t'
grp('north-hall','North Hall',[floor(hall,pw,pe)],[
 (W+'60218',d('808,756 813,756 813,733 819,733 819,726 887,726 887,719 905,719 905,726 973,726 973,733 979,733 979,755')),
 (W+'370ab',d('808,772 813,772 813,796 819,796 826,803 826,860 837,860')),
 (W+'bcf80',d('979,773 979,796 973,796 966,803 966,860 955,860')),
 (W+'1aee3',d('889,916 889,911 813,911 813,884')),
 ('ledge-tf5d96',d('858,839 813,884')),
 (W+'9d7ae',d('903,916 903,911 951,911')),
 (W+'778be',d('969,911 979,911 979,884')),
 ('ledge-teda7a',d('934,839 979,884')),
 (W+'06f9e',d(pw,close=True)),(W+'1e2d6',d(pe,close=True))],
 [('north-hall-west',floor('776,756 808,756 808,772 776,772')),('north-hall-south',floor('889,916 903,916 903,948 889,948'))])
grp('northeast-corridor','Northeast Corridor',[floor('979,755 1097,755 1097,865 1079,865 1079,773 979,773')],[
 (W+'afb24',d('979,755 1097,755 1097,865')),(W+'4f0b5',d('979,773 1079,773 1079,865'))])
def octa(x,y): return ' '.join(f'{x+a},{y+b}' for a,b in [(-9,-27),(9,-27),(27,-9),(27,9),(9,27),(-9,27),(-27,9),(-27,-9)])
root='1085,891 1091,890 1095,896 1092,902 1087,904 1082,899'
grp('northwest-chamber','Northwest Round Chamber',[floor(octa(1088,892),root)],[
 (W+'8b886',d('1097,865 1115,883')),(W+'8fa79',d('1097,919 1115,901')),
 (W+'bac9f',d('1079,919 1061,901 1061,883 1079,865')),
 ('wall-root',d(root,close=True),'rm-s-wall')])
grp('northeast-chamber','Northeast Round Chamber',[floor(octa(1216,892))],[
 (W+'ec9cb',d('1189,883 1207,865')),(W+'d97b3',d('1225,865 1243,883 1243,901 1225,919')),(W+'ffbf0',d('1189,901 1207,919'))],
 [('northeast-chamber-north',floor('1207,833 1225,833 1225,865 1207,865'))])
grp('southeast-chamber','Southeast Round Chamber',[floor(octa(1216,1020))],[
 (W+'91ae5',d('1189,1011 1207,993')),(W+'65778',d('1225,993 1243,1011 1243,1029 1225,1047 1207,1047 1189,1029'))])
grp('southwest-chamber','Southwest Round Chamber',[floor(octa(1088,1020))],[
 (W+'a4713',d('1097,993 1115,1011')),(W+'eae9c',d('1079,993 1061,1011 1061,1029 1079,1047')),(W+'976de',d('1097,1047 1115,1029'))])
grp('ring-corridors','Corridors between the Round Chambers',[floor(x) for x in (
 '1115,883 1189,883 1189,901 1115,901','1207,919 1225,919 1225,993 1207,993','1115,1011 1189,1011 1189,1029 1115,1029','1079,919 1097,919 1097,993 1079,993')],[
 (W+'84407',d('1115,883 1189,883')),(W+'313a3',d('1115,901 1189,901')),(W+'b45f4',d('1225,919 1225,993')),(W+'2ba9a',d('1207,919 1207,993')),
 (W+'67c61',d('1115,1011 1189,1011')),(W+'897be',d('1115,1029 1189,1029')),(W+'573cd',d('1097,919 1097,993')),(W+'0a90d',d('1079,919 1079,993'))])
grp('east-corridor','East Corridor',[floor('1079,1047 1097,1047 1097,1093 1043,1093 1043,1075 1079,1075')],[
 (W+'2781e',d('1097,1047 1097,1093 1043,1093')),(W+'f5610',d('1079,1047 1079,1075 1043,1075'))])
grp('middle-corridor','Middle Corridor',[floor('951,911 969,911 969,1065 951,1065')],[
 (W+'6de90',d('951,911 951,1065')),(W+'89fbe',d('969,911 969,1065'))])
grp('square-hall','Square Hall',[floor('941,1065 1043,1065 1043,1167 1032,1167 1032,1172 1016,1172 1016,1167 941,1167')],[
 (W+'25eef',d('951,1065 941,1065 941,1167 951,1167')),(W+'9ff0e',d('969,1065 1043,1065 1043,1075')),
 (W+'7955f',d('1043,1093 1043,1167 1032,1167 1032,1172')),(W+'e46a9',d('1016,1172 1016,1167 969,1167'))],
 [('square-hall-south',floor('1016,1172 1032,1172 1032,1204 1016,1204'))])
grp('southwest-corridor','Southwest Corridor',[floor('951,1167 969,1167 969,1221 923,1221 923,1203 951,1203'),floor('823,1172 841,1172 841,1203 869,1203 869,1221 823,1221')],[
 (W+'5612e',d('951,1167 951,1203 923,1203')),(W+'e5b08',d('969,1167 969,1221 923,1221')),
 (W+'8c2fa',d('841,1172 841,1203 869,1203')),(W+'a87c5',d('823,1172 823,1221 869,1221'))],
 [('southwest-corridor-north',floor('823,1140 841,1140 841,1172 823,1172'))])
grp('south-chamber','South Round Chamber',[floor(octa(896,1212))],[
 (W+'c7342',d('869,1203 887,1185 905,1185 923,1203')),(W+'b4025',d('869,1221 887,1239')),(W+'3d81a',d('923,1221 905,1239'))])
grp('south-corridor','South Corridor',[floor('887,1239 905,1239 905,1330 887,1330')],[
 (W+'51c2b',d('887,1239 887,1330 905,1330 905,1239'))])
n=[0]
def num(m): n[0]+=1; return f'id="floor-{n[0]}"'
out=[re.sub(r'id="(floor|context)-[^"]*"',num,o).replace('wall-root','wall-1') for o in out]
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
