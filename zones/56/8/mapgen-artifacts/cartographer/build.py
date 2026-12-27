import re,subprocess,sys,io,contextlib
from shapely.geometry import Polygon,LineString,MultiLineString,Point
from shapely.ops import unary_union,linemerge
buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(open('scratch/base.py').read())
P=lambda s:[tuple(int(v) for v in t.split(',')) for t in s.split()]
ext=P(re.search(r' ext (.*)',buf.getvalue()).group(1))
def splice(a,b,new):
    global ext
    i=ext.index(a); ext=ext[i:]+ext[:i]; j=ext.index(b); ext=[a]+P(new)+ext[j:]
# passages, squared off at the data's cut
splice((753,840),(717,840),'745,838 742,833 741,826 731,826 730,833 726,839')
splice((677,1040),(653,1048),'679,1028 678,1019 667,1019 666,1034')
splice((795,1072),(807,1076),'794,1088 807,1088')
splice((980,1079),(1000,1070),'985,1084 986,1093 998,1093')
# gully: cuts, lake and cliff
splice((845,1102),(948,1084),'847,1105 851,1107 858,1106 862,1108 865,1114 866,1120 863,1126 859,1133 846,1142 846,1152 877,1152 896,1152 896,1088 918,1088 948,1088')
splice((957,1062),(979,1070),'968,1063 970,1069')
for a,b,n in [((840,1009),(843,1031),'850,1014 847,1018'),((842,946),(844,966),'839,950 841,954 846,955 845,963')]: splice(a,b,n)
T=1.2
keep=set(P('847,1018 845,963 865,1114 866,1120 863,1126 859,1133 846,1142 846,1152 877,1152 896,1152 896,1088 918,1088 948,1088 948,1084 741,826 731,826 667,1019 678,1019 794,1088 807,1088 986,1093 998,1093 742,833 730,833 1210,1051'))
def simp(r,k=keep,t=T):
    out=[];n=len(r);idx=[i for i,p in enumerate(r) if p in k] or [0,n//2]
    for a,b in zip(idx,idx[1:]+[idx[0]+n]):
        seg=[r[i%n] for i in range(a,b+1)]
        s=list(LineString(seg).simplify(t).coords) if len(seg)>1 else seg
        out+=s[:-1]
    return [(round(x),round(y)) for x,y in out]
ext=simp(ext)
big=P('') if 0 else [
P('1050,1051 1061,1040 1064,1007 1068,1004 1071,994 1075,993 1076,983 1076,973 1073,968 1063,965 1063,941 1057,934 1058,923 1062,923 1072,933 1092,935 1099,942 1102,952 1108,954 1119,955 1125,953 1127,949 1137,946 1141,935 1171,935 1178,929 1189,930 1189,934 1179,942 1178,947 1178,967 1176,976 1167,981 1165,985 1140,985 1131,975 1127,973 1117,974 1109,981 1107,998 1108,1004 1113,1006 1114,1027 1108,1033 1106,1042 1101,1044 1100,1049 1079,1050 1069,1049 1060,1056 1052,1055'),
P('941,937 947,934 963,935 968,933 975,946 986,956 986,1027 980,1033 978,1042 974,1044 972,1048 954,1049 952,1039 942,1034 947,1030 948,1018 953,1011 954,999 948,992 948,985 941,978 947,967 948,954 943,946')]
rings=[]
for h in ps[0].interiors:
    q=Polygon(h)
    if 8<q.area<45:
        x,y=round(q.centroid.x),round(q.centroid.y); rings.append([(x-4,y),(x-2,y-3),(x+2,y-3),(x+4,y),(x+2,y+3),(x-2,y+3)])
    elif q.area<3000 and q.area>8: rings.append([(round(x),round(y)) for x,y in q.simplify(.8).exterior.coords[:-1]])
rock1=P('986,935 991,929 997,929 998,941 987,941')
rock2=[(2176-x,1984-y) for x,y in rock1]
floor=Polygon(ext,big+rings)
Npool=Polygon(P('875,956 885,950 887,944 893,938 898,938 902,941 904,951 912,952 917,957 917,963 904,968 899,975 899,982 891,982 889,976 881,973 879,966 875,961'))
Epool=Polygon(P('892,1003 901,1003 904,1011 913,1016 917,1021 917,1026 903,1024 900,1019 895,1016'))
Wpool=Polygon(P('875,1022 889,1023 892,1029 898,1031 901,1044 892,1044 879,1034 875,1027'))
lake=Polygon(P('893,1066 902,1066 903,1072 912,1075 914,1083 918,1088 896,1088 896,1152 877,1152 873,1145 872,1139 864,1138 859,1133 863,1126 866,1120 865,1114 869,1112 874,1104 875,1086 889,1079 893,1074'))
srock=P('886,1088 889,1086 893,1086 896,1088 896,1092 893,1095 889,1095 886,1092')
brock=P('872,1139 876,1130 883,1126 890,1129 893,1134 897,1142 893,1150 886,1154 877,1152 873,1145')
floor=floor.difference(unary_union([Npool,Epool,Wpool,lake,Polygon(rock1),Polygon(rock2)])).buffer(0)
opens=[P(s) for s in ['741,826 731,826','667,1019 678,1019','794,1088 807,1088','986,1093 998,1093','918,1088 948,1088','846,1152 877,1152','892,1003 901,1003','892,1044 901,1044']]
fl=[p for p in getattr(floor,'geoms',[floor]) if p.area>20]
floor=unary_union(fl)
print('floor pieces',[(round(p.area),p.bounds) for p in fl])
bnd=floor.boundary.difference(unary_union([LineString(o) for o in opens]).buffer(.15))
C=lambda s:LineString(P(s))
led=[C('845,963 853,962 862,963 868,969 870,977 875,983 884,985 891,982'),C('899,982 903,983 905,990 903,998 901,1003'),
C('892,1003 888,999 882,999 877,1004 874,1012 866,1016 856,1019 847,1018'),
C('901,1044 905,1049 911,1051 917,1047 918,1041 922,1036 932,1033 939,1031 947,1030'),
C('892,1044 888,1049 887,1060 893,1066'),C('902,1066 911,1063 919,1065 924,1070 926,1077 930,1084 938,1086 948,1084'),
C('968,933 977,935 986,935'),C('1208,1051 1199,1049 1190,1049'),C('865,1114 866,1120 863,1126 859,1133')]
near=bnd.buffer(.3)
rk=[LineString(srock+srock[:1]),LineString(brock+brock[:1]).difference(near)]
def lines(g):
    g=linemerge(g) if g.geom_type!='LineString' else g
    return list(getattr(g,'geoms',[g]))
W=[]
under=Polygon([(892,1003),(901,1003),(901,1044),(892,1044)])
hid=[l for l in lines(bnd.intersection(under)) if l.length>2]
bnd=bnd.difference(under)
for g in [bnd]+rk: W+=[l for l in lines(g) if l.length>2]
nw=len(W); W+=led
AR=['west-caves','gully','central-caves','east-caves']
def area(x,y):
    if x<838: return AR[0]
    if x<960: return AR[1]
    if x<1214: return AR[2]
    return AR[3]
out={a:[] for a in AR+['storehouses','rope-bridge','passages']}
nid={'wall':0,'floor':0,'ledge':0}
def el(a,kind,layer,cls,d,extra=''):
    nid[kind]+=1
    out[a].append(f'<path id="{kind}-{nid[kind]}" data-layer="{layer}" class="{cls}" d="{d}"{extra}/>')
D=lambda c,z=False:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in c)+(' Z' if z else '')
def poly(p): return ' '.join(D(list(r.coords)[:-1],True) for r in [p.exterior,*p.interiors])
for p in fl: el('gully' if p.area<3000 else 'central-caves','floor','floor-L0','rm-f-floor_field',poly(p))
for n,l in enumerate(W):
    kd='ledge' if n>=nw else 'wall'
    c=[(round(x),round(y)) for x,y in l.coords]; c=[c[0]]+[b for a,b in zip(c,c[1:]) if a!=b]
    closed=c[0]==c[-1]
    ar=[area((a[0]+b[0])/2,0) for a,b in zip(c,c[1:])]
    if len(set(ar))==1: el(ar[0],kd,'walls','rm-s-wall',D(c[:-1] if closed else c,closed)); continue
    if closed:
        k=next(i for i in range(len(ar)) if ar[i]!=ar[i-1]); c=c[k:-1]+c[:k+1]; ar=ar[k:]+ar[:k]
    s=0
    for i in range(1,len(ar)+1):
        if i==len(ar) or ar[i]!=ar[s]: el(ar[s],kd,'walls','rm-s-wall',D(c[s:i+1])); s=i
# bridge
for l in hid: el('rope-bridge','wall','walls-hidden','rm-s-wall',D(l.coords))
el('rope-bridge','floor','floor-L1','rm-f-floor_built','M892,1002 L901,1002 L901,1045 L892,1045 Z')
for x in (892,901): el('rope-bridge','wall','walls','rm-s-wall_built',f'M{x},1003 L{x},1044')
# storehouses: deck floor, lines
S=[('718,889 718,874 736,874 736,873 744,873 744,889',['718,889 718,874 736,874 736,882','744,889 744,874'],0),
('718,903 718,918 736,918 736,919 744,919 744,903',['718,903 718,918 736,918 736,909','744,903 744,918'],0),
('718,953 718,938 736,938 736,937 744,937 744,953',['718,953 718,938 736,938 736,946','744,953 744,938'],0),
('1038,1095 1038,1110 1056,1110 1056,1111 1064,1111 1064,1095',['1038,1095 1038,1110 1056,1110 1056,1101','1064,1095 1064,1110'],0),
('1176,1095 1176,1111 1184,1111 1184,1110 1203,1110 1203,1095',['1203,1095 1203,1110 1184,1110 1184,1101','1176,1095 1176,1110'],0),
('1038,1145 1038,1130 1056,1130 1056,1139 1064,1139 1064,1145',['1038,1145 1038,1130 1056,1130 1056,1139 1064,1139 1064,1145'],1),
('1203,1145 1203,1130 1184,1130 1184,1139 1176,1139 1176,1145',['1203,1145 1203,1130 1184,1130 1184,1139 1176,1139 1176,1145'],1)]
for f,ls,u in S:
    el('storehouses','floor','floor-L1','rm-f-floor_built',D(P(f),True))
    for l in ls: el('storehouses','wall','walls','rm-s-wall_built',D(P(l)),' data-unreached="1"' if u else '')
for c in ['731,826 728,821 727,810 727,794 743,794 743,810 743,821 741,826','667,1019 667,1007 675,999 680,986 692,986 691,999 684,1008 678,1013 678,1019',
 '794,1088 794,1097 790,1106 790,1120 807,1120 807,1088','986,1093 984,1096 978,1102 974,1107 974,1125 1005,1125 1005,1107 1000,1102 998,1093',
 '918,1088 919,1099 925,1108 929,1120 936,1120 937,1106 942,1098 948,1088','846,1152 847,1168 848,1184 888,1184 884,1166 877,1152']:
    el('passages','floor','context','rm-f-floor_field',D(P(c),True))
s=open('drawing.svg').read()
names={'west-caves':'West caves','gully':'Gully','central-caves':'Central caves','east-caves':'East caves','storehouses':'Storehouses','rope-bridge':'Rope bridge','passages':'Passages'}
order=['passages','central-caves','gully','west-caves','east-caves','storehouses','rope-bridge']
body='\n'.join(f'<g id="{a}" data-name="{names[a]}">\n'+'\n'.join(out[a])+'\n</g>' for a in order)
open('out/drawing.svg','w').write(s.replace('</svg>',body+'\n</svg>'))
print(nid)
