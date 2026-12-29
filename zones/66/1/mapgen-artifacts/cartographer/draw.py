import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
def d(pts,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
# exterior, clockwise from the north passage (east jamb) ... to its west jamb; pieces share end points
ext=[
('nw-caves','wall-t833eb','935,896 935,904 944,911 947,920 948,927 943,932 935,938 934,946 935,960 931,973 934,980 934,988 938,991 950,989 958,987 968,987 972,992'),
('nw-caves','wall-te73da','972,992 968,997 950,999 944,1001 936,1004 928,1001 921,1004 912,1004 898,998 884,995 870,1003 864,999 860,990 857,973 858,958 860,946 856,940 848,938 843,934'),
('west-arena','wall-tb0497','843,934 829,933 815,934 811,938 811,945 808,951 808,966 818,977 823,986 823,995 817,1006 815,1011 808,1018 808,1033 811,1039 811,1046 813,1050'),
('middle-arena','wall-td4d59','813,1050 829,1051 845,1051 853,1049 855,1043 859,1040 868,1040 873,1043 880,1043 886,1046'),
('middle-arena','wall-tdb471','886,1046 893,1048 902,1048 913,1039 922,1033 933,1033 941,1039 947,1041 956,1048 969,1048 973,1046'),
('middle-arena','wall-tfd4e2','973,1046 984,1046 1005,1047 1008,1050 1008,1057 1005,1067'),
('middle-arena','wall-t4b5c0','1005,1067 1005,1074 1001,1080 1000,1091 1003,1098 1010,1102 1013,1109 1021,1112 1030,1112 1037,1109 1043,1110 1050,1114'),
('south-tunnel','wall-td1d8f','1050,1114 1051,1108 1051,1092 1053,1074 1044,1062 1049,1056 1056,1053 1066,1053 1075,1049 1085,1051 1094,1051 1099,1049 1103,1040 1113,1038 1124,1040 1133,1048'),
('south-tunnel','wall-t29c11','1133,1048 1142,1052 1158,1050 1171,1050 1177,1047'),
('east-arena','wall-t3e498','1177,1047 1173,1040 1173,1031 1176,1027 1176,1013'),
('east-arena','wall-tdae2f','1176,1013 1173,1005 1174,990 1175,980 1178,976 1189,976 1193,978 1200,979 1205,980'),
('east-arena','wall-t672eb','1205,980 1211,983 1225,984 1230,981 1239,981'),
('ne-caves','wall-tbd9ae','1239,981 1242,975 1242,961 1244,955 1249,941 1248,935 1243,932 1233,936 1226,936 1215,934 1205,935 1202,942 1197,945'),
('ne-caves','wall-t82e42','1197,945 1192,943 1178,944 1173,938 1164,932 1152,934 1139,931 1126,934 1123,937 1126,945 1126,970 1129,975 1136,976 1139,980 1139,989 1141,995'),
('ne-caves','wall-tbd634','1141,995 1139,1002 1136,1006 1128,1005 1113,1006 1108,1003 1101,996'),
('ne-caves','wall-t273f2','1101,996 1092,998 1080,997 1076,992 1080,988 1087,986 1103,987 1109,984 1116,974 1117,970 1114,958 1117,948 1109,934 1113,928 1121,924 1130,925 1139,921 1155,922 1168,923 1173,920 1176,915 1186,913 1192,914 1203,922 1216,922 1229,925 1243,922 1247,918 1246,910 1242,897 1242,885 1239,880 1232,880 1229,876 1229,868 1227,861'),
('ne-caves','wall-t67c77','1227,861 1230,852 1236,850 1244,851 1257,850'),
('ne-caves','wall-t14fb8','1257,850 1261,853 1267,859 1281,859'),
None,
('ne-caves','wall-t35db3','1281,870 1264,870 1257,874 1251,883 1253,892 1254,903 1259,920 1257,926 1257,931 1260,938 1259,950 1254,957 1253,966 1254,980'),
('east-arena','wall-teefea','1254,980 1260,983 1264,987 1264,996 1262,1000 1261,1007 1257,1014 1257,1030 1265,1041 1271,1050 1271,1062 1265,1071 1263,1075 1257,1082 1257,1096 1261,1102 1261,1108'),
('east-arena','wall-t40fdb','1261,1108 1264,1116 1264,1126 1261,1130 1244,1131 1230,1131 1226,1128'),
('east-arena','wall-tc0558','1226,1128 1213,1128 1207,1129'),
('east-arena','wall-ted353','1207,1129 1201,1133 1190,1136 1181,1136 1176,1133 1173,1127 1165,1125 1149,1125 1134,1126 1131,1129'),
('middle-arena','wall-t207e9','1131,1129 1131,1136 1128,1143 1128,1157 1132,1165 1133,1172'),
('middle-arena','wall-t9e9bd','1133,1172 1136,1178 1136,1189 1132,1193 1118,1194 1101,1194 1095,1192'),
('middle-arena','wall-t894a8','1095,1192 1082,1193 1075,1199 1062,1207 1050,1206 1038,1200 1030,1193 1018,1193 1010,1199 998,1207 986,1206 973,1199 965,1192 953,1192'),
('middle-arena','wall-t85caf','953,1192 947,1194 930,1194 916,1193 912,1190 912,1178 915,1172'),
('middle-arena','wall-t23594','915,1172 916,1165 920,1157 920,1149 917,1142 910,1138 906,1131 899,1128 889,1128'),
('middle-arena','wall-t9f838','889,1128 884,1130 866,1130 852,1129 848,1126 848,1114 851,1107'),
('middle-arena','wall-t501ff','851,1107 852,1100 856,1091 857,1079 855,1074 854,1065'),
('west-arena','wall-t82460','854,1065 851,1062 835,1061 819,1061 812,1063 810,1068 807,1071 794,1071 781,1069 776,1065'),
('west-arena','wall-teec2c','776,1065 771,1064 758,1064'),
('west-arena','wall-t7d653','758,1064 754,1067 740,1067 723,1065 720,1062 719,1056 720,1050 723,1044'),
('west-arena','wall-t66f95','723,1044 723,1039 727,1033 727,1018 721,1011 719,1005 713,998 713,986 719,977 727,966 727,951 723,945 723,940'),
('west-arena','wall-ta6d51','723,940 720,934 719,928 720,922 723,919 740,917 754,917 758,920'),
('west-arena','wall-taa76e','758,920 771,920 776,919'),
('west-arena','wall-t8e1a8','776,919 781,915 794,913 807,913 810,916 812,921 819,923 839,923 848,913 856,909 864,909 869,912 876,921 890,923 900,922 912,922 917,918'),
('nw-caves','wall-t1b164','917,918 918,910 922,904 922,896')]
isl=[('nw-caves','wall-t6a07b','886,987 878,987 872,989 869,985 867,973 870,962 870,953 873,947 874,938 878,934 893,933 900,934 909,937 919,937 923,942 923,957 920,970 920,977 923,986 922,992 915,993 898,987'),
('south-tunnel','wall-tdfe26','1062,1112 1062,1092 1062,1072 1059,1065 1062,1062 1075,1059 1082,1061 1104,1062 1111,1069 1117,1071 1129,1069 1132,1062 1136,1060 1142,1062 1158,1061 1174,1061 1178,1065'),
('east-arena','wall-t3fb99','1178,1065 1171,1075 1176,1084 1176,1096 1173,1101 1174,1110'),
('middle-arena','wall-te5082','1174,1110 1171,1113 1155,1115 1146,1115 1133,1114 1129,1107 1125,1104 1114,1104 1109,1107 1101,1107'),
('middle-arena','wall-ted7a9','1101,1107 1093,1112 1084,1112 1079,1109 1070,1109 1065,1113 1062,1112')]
def merge(ids,keep):
    ix=[k for k,e in enumerate(ext) if e and e[1] in ids]; pts=[]
    for k in ix: pts+=ext[k][2].split()[1 if pts else 0:]
    ext[ix[0]]=(ext[ix[0]][0],keep,' '.join(pts))
    for k in reversed(ix[1:]): del ext[k]
merge(['wall-t833eb','wall-te73da'],'wall-te73da')
merge(['wall-tbd9ae','wall-t82e42','wall-tbd634','wall-t273f2','wall-t67c77','wall-t14fb8'],'wall-t273f2')
merge(['wall-t7d653','wall-t66f95','wall-ta6d51'],'wall-t66f95')
merge(['wall-tfd4e2','wall-t4b5c0'],'wall-t4b5c0')
merge(['wall-t3e498','wall-tdae2f'],'wall-tdae2f')
merge(['wall-teefea','wall-t40fdb'],'wall-teefea')
merge(['wall-t207e9','wall-t9e9bd'],'wall-t9e9bd')
merge(['wall-t85caf','wall-t23594'],'wall-t23594')
merge(['wall-t9f838','wall-t501ff'],'wall-t9f838')
isl[2:]=[('middle-arena','wall-te5082',' '.join([isl[2][2]]+[q for e in isl[3:] for q in e[2].split()[1:]]))]
G={}
def put(a,s): G.setdefault(a,[]).append(s)
W='<path id="%s" data-layer="walls" class="rm-s-wall" d="%s"/>'
ring=[]
for e in ext:
    if e is None: continue
    a,i,s=e; p=P(s)
    if ring and ring[-1]!=p[0] and i!='wall-t35db3': raise SystemExit(('gap',i,ring[-1],p[0]))
    ring+= p if (not ring or ring[-1]!=p[0]) else p[1:]
    put(a,W%(i,d(p)))
i1=P(isl[0][2]); put('nw-caves',W%(isl[0][1],d(i1,1)))
i2=[]
for a,i,s in isl[1:]:
    p=P(s); assert not i2 or i2[-1]==p[0],i
    i2+=p if not i2 else p[1:]; put(a,W%(i,d(p)))
assert i2[0]==i2[-1]
def L(a,i,pts): put(a,W%(i,d(pts)))
# ledge pieces of the west arena; the other arenas repeat them turned (T-07)
left_n='735,952 734,968 742,980 745,988 743,995 740,1000'
left_s='752,994 749,1003 748,1011 742,1018 736,1022 735,1032'
cornA='735,952 731,948 731,941 739,941 744,936 749,928 750,925 757,925 761,928'   # platform + two footbridges
hollA='735,952 738,948 750,947 755,944 754,934 756,930 761,928'
cornB='780,927 781,924 787,924 787,931 793,937 800,941 803,942 803,949 800,953'
hollB='780,927 781,931 781,942 784,947 795,946 800,953'
right='800,953 800,966 798,976 801,984 804,992 803,999 801,1006 800,1031'
top='761,928 770,927 780,927'
fy=lambda k:lambda p:(p[0],k-p[1])
I=lambda p:p
Ws=fy(1984)
rot=lambda p:(1984-p[0],2048-p[1])
T1=lambda p:(p[1]-64,p[0]+320)
sh=lambda dx,dy,f=I:lambda p:(f(p)[0]+dx,f(p)[1]+dy)
fb=[4,2,30]  # last floor, hidden wall and ledge number used
def bridge(a,f,box,edge,h1,h2):
    x0,y0,x1,y1=box
    fb[0]+=1; put(a,'<path id="floor-%d" data-layer="floor-L1" class="rm-f-floor_built" d="%s"/>'%(fb[0],d([f(p) for p in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]],1)))
    fb[2]+=1; put(a,'<path id="ledge-%d" data-layer="walls" class="rm-s-wall_built" d="%s"/>'%(fb[2],d([f(p) for p in P(edge)])))
    for h in (h1,h2):
        fb[1]+=1; put(a,'<path id="wall-%d" data-layer="walls-hidden" class="rm-s-wall" d="%s"/>'%(fb[1],d([f(p) for p in P(h)])))
def M(a,i,s,f=I):
    pts=P(s)
    if s not in (cornA,cornB): return L(a,i,[f(p) for p in pts])
    A=s==cornA
    k=1 if A else 0
    # the corner's edge between its two footbridges keeps the id; the short ends past a bridge are lines of their own
    ends=[pts[0:2],pts[-2:]]
    L(a,i,[f(p) for p in pts[2:-2]])
    for e in ends:
        fb[2]+=1; L(a,'ledge-%d'%fb[2],[f(p) for p in e])
    if A:
        bridge(a,f,(727,937,731,950),'731,948 731,941','731,941 727,941','731,948 727,948')
        bridge(a,f,(748,921,761,925),'750,925 757,925','750,925 750,921','757,925 757,921')
    else:
        bridge(a,f,(778,919,791,924),'781,924 787,924','781,924 781,919','787,924 787,919')
        bridge(a,f,(803,940,807,953),'803,942 803,949','803,942 807,942','803,949 807,949')
w,e,m='west-arena','east-arena','middle-arena'
M(w,'ledge-ta4b5e',left_n); M(w,'ledge-t308ba',left_s)
M(w,'auto',cornA); M(w,'ledge-tf3a37',hollA); M(w,'auto',top)
M(w,'ledge-t6f327',cornB); M(w,'ledge-t45490',hollB); M(w,'ledge-t6bc85',right)
M(w,'auto',cornA,Ws); M(w,'ledge-t87c25',hollA,Ws); M(w,'auto',top,Ws)
M(w,'ledge-tad782',cornB,Ws); M(w,'ledge-td7133',hollB,Ws)
ME=lambda p:(1984-p[0],p[1]+64)  # the east arena is the west one mirrored
M(e,'ledge-t05ee7',left_s,ME); M(e,'ledge-tf495c',left_n,ME)
M(e,'auto',cornA,rot); M(e,'auto',hollA,rot); M(e,'auto',top,rot)
M(e,'ledge-t89e62',cornB,rot); M(e,'ledge-t327c1',hollB,rot)
RW=lambda p:rot(Ws(p))
M(e,'auto',cornA,RW); M(e,'ledge-tf0c6a',hollA,RW); M(e,'auto',top,RW)
M(e,'ledge-t45c1a',cornB,RW); M(e,'ledge-t3e6dd',hollB,RW)
M(e,'auto','1184,1017 1185,1027 1181,1036 1179,1043 1177,1047'); M(e,'auto','1178,1065 1182,1070 1184,1077 1184,1095')
# middle arena
M(m,'ledge-t5be70',left_n,T1); M(m,'ledge-t439ac',left_s,T1)
M(m,'ledge-ta1499',cornA,T1); M(m,'ledge-tb481a',hollA,T1)
TS=lambda p:T1(Ws(p))
M(m,'ledge-t9562a',cornA,TS); M(m,'auto',hollA,TS)
SW=sh(128,64,Ws); SL=sh(192,128,Ws); SR=lambda p:(2048-SL(p)[0],SL(p)[1]); NR=sh(320,192)
for i,j,f in(('ledge-t2a8c3','ledge-tdfe7b',SW),('ledge-t5124f','ledge-tc6757',SL),('ledge-ta65af','ledge-t5e637',SR)):
    M(m,i,cornA,f); M(m,j,hollA,f)
M(m,'ledge-t39ea8',cornB,NR); M(m,'ledge-t2d896',hollB,NR)
def seg(i,s,f0,p0,f1,p1): L(m,i,[f0(p0)]+P(s)+[f1(p1)])
a0,a1,b0,b1=(735,952),(761,928),(780,927),(800,953)
seg('auto','864,1088',T1,a1,SW,a0)
seg('auto','911,1121 918,1115 928,1114',SW,a1,I,(928,1114))
L(m,'ledge-t48ca3',[(934,1119),(935,1121),(931,1128),(930,1135),(927,1143),(928,1153),SL(a0)])
L(m,'ledge-tb9b4f',[TS(a1)]+P('993,1095 990,1104 989,1112 985,1119 990,1125 998,1126 1004,1123 1008,1119 1022,1120 1040,1118 1047,1114 1050,1114'))
seg('ledge-t4ff13','1070,1117 1078,1119',I,(1065,1113),NR,b0)
seg('ledge-te40b9','1121,1152',NR,b1,SR,a0)
seg('ledge-td0225','968,1185 990,1188 1003,1184 1017,1185 1035,1185 1052,1188 1067,1184 1082,1185',SL,a1,SR,a1)
M(m,'auto','913,1108 919,1101 928,1101 936,1106'); M(m,'ledge-tbf173','943,1109 947,1117 945,1127 940,1132 937,1139 931,1144 927,1143')
M(m,'ledge-tb2632','993,1095 984,1102 982,1109 977,1114 974,1123 979,1129 985,1135 992,1138 1003,1138 1008,1133')
M('nw-caves','auto','857,925 856,932 852,937 848,938'); M('nw-caves','auto','917,918 922,919 929,920')
H='<path id="auto" data-layer="walls-hidden" class="rm-s-wall" d="%s"/>'
put(m,H%'M928,1114 L934,1119'); put(m,H%'M936,1106 L943,1109')
B='<path id="%s" data-layer="walls" class="rm-s-wall_built" d="%s"/>'
put(m,B%('wall-t91c2d','M928,1114 L940,1102 L940,1094 L944,1090 L953,1090 L957,1094 L957,1103 L953,1107 L945,1107 L934,1119'))
trees=[(759,1024,4,2),(771,961,3,1),(902,1091,3,1),(1013,1154,3,1),(1089,1143,3,1),(1223,1018,3,1),(1201,1061,3,1)]
T=[[(x-b,y-r),(x+b,y-r),(x+r,y-b),(x+r,y+b),(x+b,y+r),(x-b,y+r),(x-r,y+b),(x-r,y-b)] for x,y,r,b in trees]
for n0,t in enumerate(T): put([w,w,m,m,m,e,e][n0],W%('wall-%d'%(101+n0),d(t,1)))
fl='<path id="auto" data-layer="%s" class="%s" d="%s"/>'
floors=[fl%('floor-L0','rm-f-floor_field" fill-rule="evenodd',d(ring,1)+' '+d(i1,1)+' '+d(i2[:-1],1)+''.join(' '+d(t,1) for t in T)),
fl%('floor-L1','rm-f-floor_built','M928,1114 L940,1102 L940,1094 L944,1090 L953,1090 L957,1094 L957,1103 L953,1107 L945,1107 L934,1119 Z'),
fl%('context','rm-f-floor_field" data-covered="yes','M922,896 L922,860 L935,860 L935,896 Z'),
fl%('context','rm-f-floor_field" data-covered="yes','M1281,859 L1317,859 L1317,870 L1281,870 Z')]
names={'ground':'Ground','west-arena':'West arena','middle-arena':'Middle arena','east-arena':'East arena','nw-caves':'North-west caves','ne-caves':'North-east caves','south-tunnel':'Low tunnel'}
G['ground']=floors
n={'wall':0,'floor':0,'ledge':0}
def ids(s):
    k='floor' if ('floor-L' in s or 'context' in s) else ('wall' if 'hidden' in s else 'ledge')
    if 'id="auto"' in s: n[k]+=1; s=s.replace('id="auto"',f'id="{k}-{n[k]}"')
    return s
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
body='\n'.join(f'<g id="{k}" data-name="{v}">\n'+'\n'.join(map(ids,G[k]))+'\n</g>' for k,v in names.items())
open('out/drawing.svg','w').write(head+'\n'+body+'\n</svg>\n')
from collections import Counter
c=Counter(re.findall(r' id="([^"]+)"',body)); print([k for k,v in c.items() if v>1],len(c))
