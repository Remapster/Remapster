import re,math
from shapely.geometry import Polygon,LineString,Point
P=lambda s:[tuple(map(int,p.split(','))) for p in s.replace('L','').replace('M','').split()]
land={
'north-west-islet':P("581,886 585,889 596,888 605,881 610,888 618,890 630,892 635,887 631,874 619,861 620,842 609,836 603,835 599,838 582,839 582,850 587,854 583,858 579,874"),
'west-islet':P("642,904 643,914 649,925 642,959 644,970 657,983 659,997 666,1005 670,1018 668,1031 648,1030 646,1042 651,1046 643,1063 645,1078 649,1081 660,1081 669,1073 676,1080 695,1084 700,1077 695,1068 684,1054 685,1043 698,1045 705,1038 706,1030 699,1004 710,1004 719,1016 727,1019 738,1010 749,998 757,995 759,986 765,969 764,950 751,937 748,922 729,903 720,904 708,916 701,917 689,904 682,901 661,905 646,898"),
'stump-islet':P("796,949 787,944 778,934 778,928 784,924 787,911 794,910 801,905 808,905 816,915 817,923 822,929 824,936 820,943 810,951 802,950"),
'north-saddle':P("776,986 777,967 796,962 802,964 811,971 825,954 827,946 838,938 840,931 838,924 842,916 861,917 874,905 885,899 896,899 900,905 898,912 881,931 888,940 889,953 872,958 854,952 853,965 848,977 841,983 826,984 826,996 822,1004 803,1003 790,1015 780,1017 775,1010 776,993"),
'north-islet':P("908,887 908,880 917,873 918,868 903,852 905,840 919,838 926,840 931,847 940,840 951,839 955,842 957,855 949,874 955,880 953,889 937,890 912,890"),
'south-west-stump':P("709,1098 711,1108 718,1114 712,1128 721,1140 729,1144 742,1138 756,1134 760,1128 759,1121 754,1114 752,1107 741,1104 736,1098 726,1098 713,1092"),
'arch-islet':P("771,1141 770,1158 784,1175 787,1189 793,1196 813,1199 835,1195 853,1213 858,1214 887,1206 893,1196 899,1195 911,1208 919,1211 924,1203 931,1202 940,1191 942,1176 955,1169 954,1164 939,1153 940,1148 955,1130 954,1121 943,1115 935,1107 921,1106 912,1093 908,1094 897,1109 887,1098 859,1090 853,1091 835,1109 826,1108 817,1096 810,1093 788,1098 781,1095 776,1097 773,1104 777,1117 774,1133"),
'middle-stump':P("978,1128 979,1137 987,1137 991,1141 1000,1144 1014,1133 1014,1126 1010,1118 1009,1109 1001,1098 993,1097 986,1102 979,1104 976,1115 976,1122"),
'south-mound':P("1031,1116 1035,1120 1030,1128 1019,1136 1023,1143 1029,1150 1036,1154 1044,1153 1050,1151 1056,1147 1056,1143 1052,1138 1058,1131 1075,1133 1080,1130 1082,1123 1080,1117 1082,1103 1086,1096 1083,1089 1074,1090 1066,1099 1049,1091 1034,1093 1031,1097 1032,1103 1030,1110"),
'centre-islet':P("1096,1082 1110,1079 1123,1067 1140,1069 1145,1060 1145,1052 1145,1031 1136,1029 1126,1033 1120,1031 1111,1027 1095,1031 1096,1044 1103,1053 1096,1059 1092,1079"),
'north-stump':P("1102,988 1103,982 1111,970 1119,969 1126,974 1133,976 1136,987 1142,992 1141,999 1133,1009 1124,1011 1118,1015 1107,1014 1100,1007 1098,996"),
'north-mound':P("1030,893 1039,889 1056,891 1060,897 1058,910 1068,904 1080,903 1083,906 1085,919 1081,934 1077,938 1082,942 1082,951 1070,969 1071,978 1080,987 1080,993 1073,996 1069,1009 1055,1015 1049,1015 1040,1005 1039,997 1034,992 1032,984 1042,970 1041,962 1045,931 1034,919 1029,909"),
'east-stump':P("1167,1061 1171,1073 1183,1077 1197,1081 1202,1077 1208,1063 1206,1056 1201,1051 1200,1043 1192,1034 1185,1033 1178,1038 1172,1039 1166,1054"),
'east-islet':P("1203,1092 1196,1102 1191,1106 1178,1108 1158,1129 1160,1137 1173,1149 1172,1158 1160,1167 1157,1174 1162,1196 1159,1203 1161,1208 1169,1211 1181,1207 1217,1214 1226,1212 1239,1200 1253,1197 1260,1191 1263,1171 1259,1149 1272,1137 1275,1128 1275,1122 1263,1118 1255,1108 1241,1106 1235,1095 1217,1090 1208,1090"),
'east-saddle':P("1288,1124 1288,1143 1296,1145 1302,1143 1315,1131 1334,1132 1338,1118 1355,1119 1364,1110 1365,1105 1362,1097 1366,1081 1369,1075 1374,1073 1378,1080 1386,1082 1398,1080 1402,1074 1399,1064 1411,1061 1414,1055 1409,1038 1404,1033 1397,1033 1391,1033 1379,1030 1351,1030 1349,1040 1355,1047 1346,1066 1339,1072 1338,1078 1328,1088 1324,1098 1305,1091 1289,1093 1287,1108 1290,1118"),
'far-east-islet':P("1409,1090 1410,1101 1423,1116 1416,1122 1414,1130 1417,1144 1428,1145 1443,1131 1458,1133 1464,1130 1466,1111 1465,1094 1456,1093 1449,1099 1446,1095 1430,1089 1420,1084 1413,1085"),
}
# wrecks: one drawing, turned
NW=dict(hull=P("930,917 934,911 940,907 1005,882 1016,882 1022,886 1025,891 1026,898 1026,904 1023,909 1016,913 952,937 944,939 937,937 931,929"),
 port=P("930,917 966,904"),star=P("937,937 973,924"),rail=P("964,898 966,904 970,909 973,917"))
def rot(p):
    a=math.radians(17.5);c,s=math.cos(a),math.sin(a);x,y=p[0]-942.5,p[1]-923.5
    return (round(980+x*c+y*s),round(1219-x*s+y*c))
SW={k:[rot(p) for p in v] for k,v in NW.items()}
SW['rail']=P('1002,1197 1007,1204 1009,1210 1012,1214')  # its flight is on the other side
land['north-wreck']=NW['hull'];land['south-wreck']=SW['hull']
B=lambda a,b,l,r:(a,b,P(l),P(r))
bridges=[
B('north-west-islet','west-islet',"635,887 640,893 646,898","630,892 636,899 642,904"),
B('west-islet','north-saddle',"759,986 768,984 776,986","757,995 767,991 776,993"),
B('stump-islet','north-saddle',"796,949 796,962","802,950 802,964"),
B('north-saddle','north-islet',"896,899 908,887","900,905 912,890"),
B('west-islet','south-west-stump',"700,1077 705,1086 713,1092","695,1084 700,1091 709,1098"),
B('south-west-stump','arch-islet',"760,1128 774,1133","756,1134 763,1139 771,1141"),
B('arch-islet','middle-stump',"954,1121 964,1121 976,1122","955,1130 964,1128 978,1128"),
B('middle-stump','south-mound',"1010,1118 1018,1113 1030,1110","1014,1126 1022,1119 1031,1116"),
B('south-mound','centre-islet',"1083,1089 1092,1079","1086,1096 1096,1082"),
B('centre-islet','north-stump',"1120,1031 1118,1015","1126,1033 1124,1011"),
B('north-stump','north-mound',"1102,988 1092,988 1080,987","1098,996 1090,994 1080,993"),
B('centre-islet','east-stump',"1145,1052 1155,1055 1166,1054","1145,1060 1155,1062 1167,1061"),
B('east-stump','east-islet',"1197,1081 1203,1092","1202,1077 1208,1090"),
B('east-islet','east-saddle',"1275,1122 1282,1118 1290,1118","1275,1128 1281,1125 1288,1124"),
B('east-saddle','far-east-islet',"1402,1074 1407,1081 1413,1085","1398,1080 1403,1087 1409,1090"),
B('north-wreck','north-mound',"1026,898 1030,898","1026,904 1030,904"),
B('south-wreck','south-mound',"1037,1162 1039,1154","1043,1162 1044,1153"),
]
opens={k:[] for k in land}
opens['north-west-islet'].append(((609,836),(603,835)))
opens['east-saddle'].append(((1397,1033),(1391,1033)))
def ins(name,p):
    "p as a vertex of the outline: itself, or a new one at the nearest point of it"
    r=land[name]
    if p in r: return p
    best=min(range(len(r)),key=lambda i:LineString([r[i],r[(i+1)%len(r)]]).distance(Point(p)))
    l=LineString([r[best],r[(best+1)%len(r)]]);q=l.interpolate(l.project(Point(p)))
    q=(round(q.x),round(q.y)); print('insert',name,p,'->',q)
    if q not in r: r.insert(best+1,q)
    return q
out={k:[] for k in land};out['plank-ways']=[]
br=[]
for a,b,l,r in bridges:
    l[0]=ins(a,l[0]);r[0]=ins(a,r[0]);l[-1]=ins(b,l[-1]);r[-1]=ins(b,r[-1])
    opens[a].append((l[0],r[0]));opens[b].append((l[-1],r[-1]));br.append((a,b,l,r))
d=lambda pts,z=False:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
rock=lambda s:P(s)
holes={
'west-islet':[P("741,951 748,959 745,964 738,970 728,975 717,966 709,971 694,975 686,974 684,960 686,951 710,946 733,946")],
'arch-islet':[],
'east-islet':[P("1212,1115 1210,1111 1204,1117 1201,1126 1201,1146 1207,1170 1216,1172 1230,1170 1231,1162 1222,1139 1230,1128 1224,1114")],
'stump-islet':[P("795,929 800,931 805,928 803,921 799,917 794,918 792,923")],
'south-west-stump':[P("737,1124 743,1123 747,1118 745,1113 740,1111 735,1114 733,1120")],
'middle-stump':[P("990,1123 995,1120 994,1114 989,1110 985,1111 984,1116")],
'north-mound':[P("1056,1002 1062,1002 1064,997 1061,991 1056,989 1052,994")],
'north-stump':[P("1120,995 1126,993 1128,987 1124,982 1119,983 1116,989")],
'east-stump':[P("1183,1058 1188,1055 1187,1050 1182,1046 1177,1047 1176,1052")],
}
# rocks that stand at the shore: a line from shore to shore, the ground behind it is rock
cutoff={'west-islet':P("685,1043 683,1036 686,1028 693,1024 704,1023"),
 'east-saddle':P("1338,1118 1336,1108 1339,1098 1348,1094 1356,1095 1362,1097")}
wr=P("851,1146 848,1144 839,1140 826,1141 815,1145 812,1152 815,1163 823,1168 833,1165 839,1164 851,1160")
er=P("864,1146 866,1139 878,1134 884,1134 890,1139 908,1137 909,1150 911,1163 890,1165 884,1170 877,1170 865,1165 864,1160")
ledges={'north-mound':P("1029,909 1034,914 1040,911 1043,903"),
 'south-mound':P("1052,1138 1047,1136 1042,1141 1036,1142"),
 'east-saddle':P("1391,1033 1385,1037 1384,1043 1388,1048 1395,1049 1403,1048")}
for n in cutoff:
    c=cutoff[n]; c[0]=ins(n,c[0]); c[-1]=ins(n,c[-1])
cnt=[0]
def el(area,layer,cls,dd,id,extra=''):
    cnt[0]+=1; kind='ledge' if id.startswith('ledge') else 'floor' if layer!='walls' else 'wall'; id=f'{kind}-{cnt[0]}'
    out[area].append(f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{dd}"{extra}/>')
for n,r in land.items():
    built='wreck' in n
    fl,wl=('rm-f-floor_built','rm-s-wall_built') if built else ('rm-f-floor_field','rm-s-wall')
    poly=Polygon(r); assert poly.is_valid,n
    fr=r
    if n in cutoff:
        c=cutoff[n]; i,j=r.index(c[0]),r.index(c[-1])
        # the shore strip behind the rock is the shorter of the two runs
        cyc=lambda a,b:(r[a:b+1] if a<=b else r[a:]+r[:b+1])
        s1,s2=cyc(i,j),cyc(j,i)
        L=lambda s:LineString(s).length
        fr = (s2+c[1:-1]) if L(s1)<L(s2) else (s1+c[::-1][1:-1])
        assert Polygon(fr).is_valid,(n,'fr')
    dd=d(fr,1)
    for h in holes.get(n,[]): dd+=' '+d(h,1)
    if n=='arch-islet': dd+=' '+d(wr+er[::-1],1)
    el(n,'floor-L0',fl,dd,'floor-'+n,' fill-rule="evenodd"' if ' Z M' in dd else '')
    if n=='arch-islet': el(n,'floor-L0','rm-f-paper',d(P("851,1146 864,1146 864,1160 851,1160"),1),'floor-arch-way')
    # shore, open at the ways
    gone=set()
    m=len(r)
    for a,b in opens[n]:
        i,j=r.index(a),r.index(b)
        k=(j-i)%m
        rng=[(i+t)%m for t in range(k)] if k<=m-k else [(j+t)%m for t in range(m-k)]
        gone|=set(rng)
    segs=[];
    st=(max(gone)+1)%m if gone else 0
    cur=[r[st]]
    for t in range(m):
        i=(st+t)%m
        if i in gone:
            if len(cur)>1: segs.append(cur)
            cur=[r[(i+1)%m]]
        else: cur.append(r[(i+1)%m])
    if len(cur)>1: segs.append(cur)
    for i,s in enumerate(segs,1): el(n,'walls',wl,d(s),f'wall-{n}-{i}')
    for i,h in enumerate(holes.get(n,[]),1): el(n,'walls','rm-s-wall',d(h,1),f'wall-{n}-rock-{i}')
    if n in cutoff: el(n,'walls','rm-s-wall',d(cutoff[n]),f'wall-{n}-shore-rock')
    if n in ledges: el(n,'walls','rm-s-wall',d(ledges[n]),f'ledge-{n}')
    if n=='arch-islet':
        el(n,'walls','rm-s-wall',d(wr),'wall-arch-rock-west'); el(n,'walls','rm-s-wall',d(er),'wall-arch-rock-east')
        el(n,'walls','rm-s-trail',d([wr[0],wr[-1]]),'trail-arch-west'); el(n,'walls','rm-s-trail',d([er[0],er[-1]]),'trail-arch-east')
    if built:
        S=NW if n[0]=='n' else SW
        for k in ('port','star','rail'):
            if k!='rail': cnt[0]+=1; continue  # F002: no side lines, their numbers stay unused
            el(n,'walls','rm-s-wall_built',d(S[k]),f'ledge-{n}-{k}')
for i,(a,b,l,r) in enumerate(br,1):
    # the floor follows each shore between the two sides so that no gap shows
    def shore(n,p,q):
        R=land[n];i,j=R.index(p),R.index(q);m=len(R);k=(j-i)%m
        return [R[(i+t)%m] for t in range(k+1)] if k<=m-k else [R[(i-t)%m] for t in range(m-k+1)]
    ring=l+shore(b,l[-1],r[-1])[1:-1]+r[::-1]+shore(a,r[0],l[0])[1:-1]
    if not Polygon(ring).is_valid: print('INVALID',a,b,ring)
    el('plank-ways','floor-L0','rm-f-floor_built',d(ring,1),f'floor-plank-{i}')
    el('plank-ways','walls','rm-s-wall_built',d(l),f'wall-plank-{i}a'); el('plank-ways','walls','rm-s-wall_built',d(r),f'wall-plank-{i}b')
el('plank-ways','context','rm-f-floor_built',d(P("603,835 609,825 609,802 615,802 615,827 609,836"),1),'context-to-map-2')
el('plank-ways','context','rm-f-floor_built',d(P("1391,1033 1389,1021 1384,1000 1390,1000 1395,1021 1397,1033"),1),'context-to-map-4')
src=re.sub(r'<g id=.*</g>\n','',open('drawing.svg').read(),flags=re.S)
body=''.join(f'<g id="{k}" data-name="{k.replace("-"," ").title()}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in out.items())
open('out/drawing.svg','w').write(src.replace('</svg>',body+'</svg>'))
