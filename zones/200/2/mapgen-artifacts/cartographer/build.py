import re,sys
from shapely.geometry import Polygon,LineString,MultiLineString,box,Point
from shapely.ops import unary_union,linemerge
G=float(sys.argv[1]) if len(sys.argv)>1 else 3   # half a doorway
def P(s): return Polygon([tuple(map(float,p.split(','))) for p in s.split()])
def cells(xs,y0,y1): return [box(a,y0,b,y1) for a,b in zip(xs,xs[1:])]
def dh(y,*xs): return [box(x-G,y-1,x+G,y+1) for x in xs]
def dv(x,*ys): return [box(x-1,y-G,x+1,y+G) for y in ys]
def hall(top,bot,up):
    return P(f"979,{bot} 979,{top+6} 986,{top} 998,{top} 1005,{top+6} 1005,{bot}") if up else P(f"979,{top} 1005,{top} 1005,{bot-6} 998,{bot} 986,{bot} 979,{bot-6}")
A={}
A['north-corridors']=dict(name='North Corridors',cls='built',parts=[P("1178,640 1178,730 1008,730 1003,732 994,741 990,741 981,732 976,730 946,730 946,742 974,742 986,754 986,770 998,770 998,754 1010,742 1114,742 1114,870 1178,870 1178,922 1152,922 1152,934 1190,934 1190,818 1178,818 1178,858 1126,858 1126,742 1190,742 1190,640")],gaps=[box(1178.01,639,1189.99,641),box(1151,922.01,1153,933.99),box(980,769,1004,771)])
A['north-chambers']=dict(name='North Chambers',cls='built',parts=[P("834,794 1062,794 1062,833 1050,833 1050,806 834,806"),hall(770,794,True)]+cells([834,864,896,928,958],770,794)+cells([834,864,896,928,958],806,830),
 gaps=dh(794,848,880,912,944)+dh(806,848,880,912,944)+dv(864,822.5)+[box(987,769,997,771),box(979.01,793,1004.99,795),box(1050.01,832,1061.99,834)])
A['central-chambers']=dict(name='Central Chambers',cls='built',parts=[
 P("858,915 889,915 889,922 903,922 903,915 922,915 922,882 934,882 934,915 953,915 953,922 967,922 967,915 998,915 998,979 1017,979 1017,986 1040,986 1045,988 1060,1003 1062,1008 1062,1088 1050,1088 1050,1011 1038,998 1017,998 1017,1005 998,1005 998,1069 967,1069 967,1062 953,1062 953,1069 934,1069 934,1102 922,1102 922,1069 903,1069 903,1062 889,1062 889,1069 858,1069 858,1005 839,1005 839,998 834,998 834,986 839,986 839,979 858,979").difference(unary_union([
  P("870,934 903,934 903,941 922,941 922,1043 903,1043 903,1050 870,1050"),P("986,934 953,934 953,941 934,941 934,1043 953,1043 953,1050 986,1050")]))]
 +[box(x0,y0,x1,y1) for x0,x1 in((870,896),(896,922),(934,960),(960,986)) for y0,y1 in((962,992),(992,1022))]
 +[box(x0,y0,x0+23,y0+21) for x0 in(870,963) for y0 in(934,1029)],
 gaps=dh(934,883.5,973)+dh(1050,883.5,973)+[g for x in(870,922,934,986) for g in dv(x,976,1008)]+dh(992,906,951)+[box(833,986.01,835,997.99),box(1050.01,1087,1061.99,1089)])
A['south-chambers']=dict(name='South Chambers',cls='built',parts=[
 P("794,1074 806,1074 806,1114 846,1114 846,1126 806,1126 806,1165 818,1178 848,1178 853,1180 862,1189 866,1189 875,1180 880,1178 1114,1178 1114,1152 1126,1152 1126,1190 882,1190 870,1202 870,1242 896,1242 896,1254 858,1254 858,1202 846,1190 816,1190 811,1188 796,1173 794,1168 794,1126 754,1126 754,1114 794,1114"),hall(1190,1214,False)]
 +cells([898,928,958],1154,1178)+cells([898,928,958],1190,1214)+cells([1026,1056,1086],1154,1178)+cells([1026,1056,1086],1190,1214),
 gaps=dh(1178,912,944,1040,1072)+dh(1190,912,944,1040,1072)+[box(987,1213,997,1215),box(979.01,1189,1004.99,1191),box(895,1242.01,897,1253.99),box(1114.01,1151,1125.99,1153)])
A['caves']=dict(name='Caves',cls='field',parts=[P("""1062,833 1062,845 1068,848 1073,854 1075,868 1074,876 1070,881 1062,884 1062,920 1066,926 1074,929 1081,928 1086,926 1094,926 1100,928 1109,929 1118,925 1129,922 1152,922
1152,934 1128,934 1124,937 1120,945 1120,952 1122,957 1122,964 1120,969 1120,976 1124,984 1128,991 1133,992 1142,991 1149,990 1156,990 1171,992 1178,998 1183,1006 1184,1014 1186,1020 1186,1028 1184,1034 1184,1042 1179,1050 1172,1055 1160,1057 1151,1058 1142,1056 1132,1057 1126,1062 1126,1102 1134,1107 1138,1113 1139,1124 1138,1133 1133,1138 1126,1140 1126,1152
1114,1152 1114,1138 1116,1131 1119,1118 1115,1127 1104,1133 1094,1133 1082,1132 1074,1131 1068,1136 1061,1138 1050,1139 1042,1138 1038,1131 1035,1126 1021,1126 1015,1123 1013,1118 1016,1115 1023,1114 1040,1114 1047,1117 1053,1119 1058,1118 1059,1113 1055,1106 1050,1100 1050,1088
1062,1088 1062,1102 1068,1106 1076,1107 1091,1107 1096,1110 1102,1116 1107,1109 1114,1100 1114,1066 1118,1054 1121,1045 1120,1035 1118,1027 1118,1020 1120,1012 1120,1006 1117,996 1113,991 1107,990 1098,992 1092,994 1085,994 1078,992 1070,991 1063,987 1058,980 1056,970 1054,963 1054,957 1056,948 1056,940 1053,929 1050,919 1050,880
1054,861 1051,870 1040,876 1031,877 1017,876 1010,872 1004,864 1010,857 1018,851 1029,851 1038,860 1045,848 1050,843 1050,833""")],
 gaps=[box(1050.01,832,1061.99,834),box(1151,922.01,1153,933.99),box(1050.01,1087,1061.99,1089),box(1114.01,1151,1125.99,1153)])
holes={'north-chambers':["860,794 866,794 868,799 869,803 869,806 861,806 855,805 855,803 860,801"],
'central-chambers':["925,971 928,971 928,979 926,981 923,980 925,977 923,974","922,1001 928,1000 931,998 934,999 934,1004 932,1007 933,1011 931,1013 929,1011 928,1007 924,1006 922,1003"],
'south-chambers':["813,1114 822,1114 820,1117 818,1118 814,1117","810,1120 816,1122 818,1124 817,1126 811,1126 810,1124 807,1123","822,1118 825,1118 826,1120 823,1124 820,1123 820,1121","794,1133 800,1135 802,1136 802,1139 799,1141 794,1142"]}
ledges={'north-corridors':[('ledge-ta4b62','M1134,858 L1132,866 L1133,870')],'south-chambers':[('ledge-t1f8a6','M858,1235 L862,1236 L870,1234')]}
used_ledges={'wall-ta4b62','wall-t1f8a6'}
ctx={'north-corridors':["1178,640 1178,624 1180,619 1189,610 1189,606 1180,597 1178,592 1178,576 1190,576 1190,590 1202,601 1202,615 1190,627 1190,640"],
'central-chambers':["834,986 834,998 800,998 800,986"],'south-chambers':["896,1242 928,1242 928,1254 896,1254","987,1214 997,1214 997,1248 987,1248"]}
tr=[(m[1],LineString([tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])])) for m in re.finditer(r'<path id="([^"]+)".*? d="([^"]+)"',open('walls.svg').read())]
used=set(used_ledges);n=0
f=lambda v:str(int(round(v)))
def d(cs,z=False):
    cs=[(f(x),f(y)) for x,y in cs]
    if z and cs[0]==cs[-1]: cs=cs[:-1]
    return 'M'+' L'.join(','.join(c) for c in cs)+(' Z' if z else '')
def poly(g): return ' '.join(d(r.coords,True) for r in [g.exterior,*g.interiors])
out=[]
for k,a in A.items():
    out.append(f'<g id="{k}" data-name="{a["name"]}">')
    H=[P(h) for h in holes.get(k,[])]
    fl=unary_union(a['parts']).difference(unary_union(H)) if H else unary_union(a['parts'])
    # openings between corridor and cells are only walls: the floor is one piece
    for g in getattr(fl,'geoms',[fl]):
        if g.area>4: n+=1; out.append(f'<path id="floor-{n}" class="rm-f-floor_{a["cls"]}" data-layer="floor-L0" fill-rule="evenodd" d="{poly(g)}"/>')
    for c in ctx.get(k,[]):
        n+=1; out.append(f'<path id="floor-{n}" class="rm-f-floor_built" data-layer="context" d="{poly(P(c))}"/>')
    w=unary_union([p.boundary for p in a['parts']]).difference(unary_union(a['gaps']))
    w=linemerge(w)
    for l in sorted(getattr(w,'geoms',[w]),key=lambda l:-l.length):
        l=l.simplify(0.01)
        if l.length<1.5: print('short',l); continue
        best=max(((t.intersection(l.buffer(2.2)).length,i) for i,t in tr if i not in used),default=(0,''))
        if best[0]>5: i=best[1]; used.add(i)
        else: n+=1; i=f'wall-{n}'
        z=l.is_ring
        out.append(f'<path id="{i}" class="rm-s-wall{"_built" if a["cls"]=="built" else ""}" data-layer="walls" d="{d(l.coords,z)}"/>')
    for h in H:
        n+=1; out.append(f'<path id="wall-{n}" class="rm-s-wall" data-layer="walls" data-hole="1" d="{poly(h)}"/>')
    for i,c in ledges.get(k,[]): out.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{c}"/>')
    out.append('</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
