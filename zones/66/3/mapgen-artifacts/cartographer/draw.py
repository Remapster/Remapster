import re
from shapely.geometry import *
from shapely.ops import nearest_points
P=lambda s:[tuple(map(int,q.split(','))) for q in s.split()]
S=lambda c:' '.join(f'{x},{y}' for x,y in c)
A={k:{'floor':[],'walls':[],'ctx':[],'l1':[]} for k in ['north-court','south-court','north-east-cave','east-cave','south-east-cave','west-tunnel','south-west-cave']}
name={'north-court':'North Court','south-court':'South Court','north-east-cave':'North-East Cave','east-cave':'East Cave','south-east-cave':'South-East Cave','west-tunnel':'West Tunnel','south-west-cave':'South-West Cave'}
W=lambda a,s,pre='wall',cls='rm-s-wall',x='',tag='polyline':A[a]['walls'].append((pre,cls,x,tag,P(s) if isinstance(s,str) else s))
# --- outer wall, from passage to passage, cut at the mouths of the tunnels
swN='730,1217 733,1202 725,1190 729,1184 736,1180 754,1177 777,1177 784,1168 806,1168 813,1175 821,1179 853,1177'
swS='742,1217 742,1202 740,1191 754,1187 766,1190 782,1191 798,1200 809,1197 812,1191 852,1191'
scW='853,1177 856,1156 851,1139 847,1121 851,1110 882,1109 892,1112 911,1108 922,1114'
scN='935,1112 949,1108 965,1111 973,1107 994,1103 999,1105 1005,1114'
scS='852,1191 857,1199 864,1201 883,1197 891,1193 901,1193 921,1207 935,1207 954,1193 995,1195 1007,1191 1009,1183 1005,1165 1001,1157 1001,1148 1004,1128'
seN='1005,1114 1037,1114 1045,1111 1052,1101 1050,1091 1050,1075 1047,1067'
seS='1004,1128 1037,1125 1050,1135 1068,1135 1074,1132 1078,1123 1075,1110 1072,1105 1064,1101 1062,1081 1063,1067'
ncA='1063,1067 1069,1065 1073,1058 1069,1037 1065,1029 1065,1021 1069,1012 1084,1001 1096,1001 1113,1004 1114,1025'
ncB='1126,1025 1127,1004 1134,1001 1137,994 1133,973 1129,965 1129,956 1132,949 1128,935'
eS='1128,935 1162,933 1173,940 1181,943 1200,941 1206,934 1205,931'
eN='1173,919 1167,922 1127,922'
pit='1173,919 1176,927 1184,929 1192,925 1199,930 1205,931 1203,915 1194,911 1186,906 1173,919'
ncC='1127,922 1131,911 1129,892 1137,882 1144,867 1143,857 1129,839 1128,824 1132,807'
neS='1132,807 1166,807 1184,804 1192,799 1195,793 1187,781 1190,769 1195,744 1199,742 1216,742'
neN='1216,730 1205,731 1194,728 1187,718 1180,716 1170,719 1159,729 1151,730'
neW='1151,742 1161,743 1176,750 1178,754 1178,782 1181,791 1179,794 1168,797 1154,794 1133,793'
ncD='1133,793 1127,785 1120,783 1101,787 1093,791 1084,791 1075,784 1059,776 1049,777 1030,791 1021,791 1013,788 1000,793 998,785 998,763 995,758 991,757 987,760 987,790 984,794 975,789 966,791 955,791 938,786 929,783 922,784 919,787 917,797 919,835 915,844 910,846 905,852 899,855 890,854 881,846 867,840 859,840 847,846 838,855 827,855 810,850 801,847 793,849 789,861 791,901 787,909 783,927 787,937 815,939 836,937 857,951 871,951 889,937 899,937 908,941 919,956 920,968 916,984'
wtO='916,984 887,987 865,983 853,996 852,1003 859,1015 858,1033 855,1054 870,1068 877,1067 887,1061 912,1061 925,1064 926,1072 922,1082 922,1114'
wtI='918,1000 883,996 868,999 866,1008 870,1018 868,1039 872,1053 880,1054 890,1050 905,1051 927,1047 939,1060 940,1067 933,1079 935,1112'
ncE='918,1000 921,1007 929,1009 947,1005 955,1001 963,1001 972,1005 983,1020 981,1041 983,1069 993,1073 1011,1069 1019,1065 1032,1065 1047,1067'
for a,l in [('south-west-cave',[swN,swS]),('south-court',[scW,scN,scS]),('south-east-cave',[seN,seS]),('north-court',[ncA,ncB,ncC,ncD,ncE]),('east-cave',[eS,eN]),('north-east-cave',[neS,neN,neW]),('west-tunnel',[wtO,wtI])]:
    for s in l: W(a,s)
W('east-cave',pit,x=' data-pit="1"',tag='polygon')
rock='1001,893 1005,884 1010,882 1014,876 1020,873 1028,873 1036,877 1038,882 1044,886 1047,892 1047,899 1043,908 1038,910 1034,916 1028,919 1021,919 1012,915 1010,910 1004,906 1001,900'
W('north-court',rock,tag='polygon')
rims=[LineString(P(s)) for s in (scW,scN,scS,ncA,ncB,ncC,ncD,ncE)]
def end(p,lines):
    g=min(lines,key=lambda l:l.distance(Point(p))); q=nearest_points(g,Point(p))[0]
    d=q.distance(Point(p)); assert d<12,(p,d)
    if d>8: print('far',p,d)
    return (round(q.x),round(q.y))
def L(a,s,lines,ends='both'):
    c=P(s)
    if ends in('both','start'): c=[end(c[0],lines)]+c
    if ends in('both','end'): c=c+[end(c[-1],lines)]
    c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
    W(a,c,'ledge'); return LineString(c)
n,s='north-court','south-court'
OPEN={'944,851','914,912','979,976','1039,1004','975,876','1003,944','1072,916','1043,848'}  # the bank is walked up at this end (28 degrees)
T=[L(n,'790,916 804,916 815,929 845,929 861,932 867,932 878,927 888,929 909,929 919,922 929,923 934,929 927,948 927,978 940,987 942,996 956,993 973,993 984,986 994,987 998,993 991,1012 991,1041 1004,1051 1006,1060 1020,1057 1042,1057 1051,1044 1059,1042 1057,1028 1057,1011 1050,1000 1050,992 1055,986 1060,986 1076,993 1105,993 1115,980 1123,979 1121,956 1125,939',rims),
L(n,'794,885 799,891 799,900 797,908 791,909',rims),
L(n,'982,796 976,799 968,800 956,799 943,797 940,805 927,814 927,845 933,852 935,860 929,870 924,870 910,864 893,864 889,869 883,875 876,876 861,882',rims,'start'),
L(n,'875,867 868,868 860,873 854,872 841,863 815,861 812,868 808,872 801,876 792,879',rims,'end'),
L(n,'1124,917 1120,904 1121,878 1124,867 1124,861 1119,850 1121,840 1121,813 1109,805 1106,796 1092,799 1075,800 1056,797 1044,800 1033,799 1014,798 1003,795',rims),
L(s,'918,1116 912,1119 904,1120 878,1119 869,1132 861,1134 863,1148 863,1170 876,1179 878,1187 899,1184 903,1179 909,1173 916,1172 931,1165',rims,'start'),
L(s,'921,1180 925,1179 932,1175 938,1175 951,1185 977,1185 987,1172 995,1170 992,1156 993,1134 980,1125 979,1117 964,1119 956,1119 942,1117',rims,'end')]
ring='987,862 992,858 996,858 1012,865 1040,865 1047,858 1058,859 1062,866 1055,884 1055,908 1062,919 1061,930 1057,934 1052,934 1036,927 1012,927 1001,934 990,933 986,924 993,908 993,883 986,874'
W(n,ring,'ledge',tag='polygon'); T.append(LinearRing(P(ring)))
for a,h in [(n,'801,908 814,909 819,913 819,923 823,926'),(n,'820,865 819,878 818,881 804,884 802,887'),(n,'930,969 935,973 943,973 947,978 949,991'),(n,'948,801 946,817 943,819 933,819 930,823'),
 (n,'994,1033 997,1037 1007,1037 1011,1042 1011,1053 1013,1055'),(n,'1033,1054 1037,1051 1037,1041 1042,1037 1055,1036'),(n,'1097,990 1101,987 1101,977 1106,973 1119,973'),(n,'1118,823 1113,819 1105,819 1101,814 1101,803 1099,801'),
 (s,'887,1122 883,1125 883,1135 881,1138 867,1139'),(s,'866,1161 869,1165 879,1165 883,1170 883,1181 885,1183'),(s,'969,1182 973,1179 973,1169 975,1166 991,1163'),(s,'990,1143 985,1139 974,1137 972,1121'),
 (n,'944,851 947,855 947,863 939,873 933,882 928,883 916,874 905,868'),(n,'914,912 922,909 934,913 946,923 947,927 938,940 932,951'),
 (n,'979,976 983,973 991,973 999,977 1010,988 1011,992 996,1015'),(n,'1039,1004 1037,1001 1037,993 1047,977 1051,974 1056,973 1068,982 1079,988'),
 (n,'975,876 973,873 972,865 984,849 989,845 998,848 1015,860'),(n,'1003,944 1001,947 993,947 974,933 973,928 988,905'),
 (n,'1072,916 1075,919 1075,927 1061,946 1056,947 1048,943 1033,932'),(n,'1043,848 1047,845 1055,845 1074,859 1075,864 1060,887')]:
    L(a,h,T,'end' if h.split()[0] in OPEN else 'both')
W('north-east-cave','1172,748 1176,742 1177,734','ledge')
# --- plank bridges
b=lambda s,e:A[n]['l1'].append((P(s),[P(x) for x in e]))
b('929,924 958,895 958,887 964,882 970,882 976,887 994,887 994,894 976,894 970,900 964,900 934,930',['929,924 958,895 958,887 964,882 970,882 976,887 994,887','994,894 976,894 970,900 964,900 934,930'])
b('1072,798 1072,838 1067,842 1067,848 1056,859 1061,864 1073,852 1080,852 1084,848 1084,842 1079,837 1079,798',['1072,798 1072,838 1067,842 1067,848 1056,859','1079,798 1079,837 1084,842 1084,848 1080,852 1073,852 1061,864'])
b('1018,926 1018,944 1012,950 1012,956 1018,962 1025,962 1031,956 1031,950 1025,944 1025,926',['1018,926 1018,944 1012,950 1012,956 1018,962 1025,962 1031,956 1031,950 1025,944 1025,926'])
# --- floors, each running on a little past its neighbour's edge (same colour, no seam)
j=lambda *ls:sum(ls,[])
R=lambda s:P(s)[::-1]
A['south-west-cave']['floor']=[j(P(swN),[(858,1177),(858,1191)],R(swS))]
A['west-tunnel']['floor']=[j([(922,984)],P(wtO),[(922,1118),(935,1118)],R(wtI),[(922,1000)])]
A['south-east-cave']['floor']=[j([(1000,1114)],P(seN),[(1047,1062),(1063,1062)],R(seS),[(1000,1128)])]
A['north-east-cave']['floor']=[j([(1127,807)],P(neS),P(neN),P(neW),[(1127,793)])]
A['east-cave']['floor']=[j([(1122,935)],P(eS),P('1199,930 1192,925 1184,929 1176,927'),P(eN),[(1122,922)])]
A[s]['floor']=[j(P(scW),P(scN),R(scS))]
A[n]['floor']=[j(P(ncA),P(ncB),P(ncC),P(ncD),P(ncE)),P(rock)]
A['north-east-cave']['ctx']=['1216,730 1252,730 1252,742 1216,742','1151,730 1115,730 1115,742 1151,742']
A[n]['ctx']=['1114,1025 1114,1061 1126,1061 1126,1025']
A['south-west-cave']['ctx']=['730,1217 730,1253 742,1253 742,1217']
# ledges stop at a bridge's landing; a lower bank under a bridge goes to walls-hidden
from shapely.ops import linemerge
br=[Polygon(f) for f,_ in A[n]['l1']]
new=[]
for pre,cls,x,tag,c in A[n]['walls']:
    if pre!='ledge': new.append((pre,cls,x,tag,c)); continue
    ln=LineString(c+[c[0]] if tag=='polygon' and c[0]!=c[-1] else c); top=any(LineString(q).equals(ln) or ln.equals(q) for q in T)
    hit=[g for g in br if g.intersects(ln)]
    if not hit: new.append((pre,cls,x,'polyline',[(round(a),round(b)) for a,b in ln.coords])); continue
    for g in hit:
        h=ln.intersection(g); ln=ln.difference(g)
        if not top:
            for q in getattr(h,'geoms',[h]):
                if q.length>3: new.append((pre,cls,' HID','polyline',[(round(a),round(b)) for a,b in q.coords]))
    ln=linemerge(ln) if ln.geom_type=='MultiLineString' else ln
    for q in getattr(ln,'geoms',[ln]):
        if q.length>4: new.append((pre,cls,x,'polyline',[(round(a),round(b)) for a,b in q.coords]))
A[n]['walls']=new
cnt={}
def i(p): cnt[p]=cnt.get(p,0)+1; return f'{p}-{cnt[p]}'
D=lambda rs:' '.join('M'+' L'.join(f'{x},{y}' for x,y in r)+' Z' for r in rs)
o=[]
for a,g in A.items():
    o.append(f'<g id="{a}" data-name="{name[a]}">')
    for c in g['ctx']: o.append(f'<path id="{i("floor")}" data-layer="context" data-covered="no" class="rm-f-floor_field" d="{D([P(c)])}"/>')
    assert Polygon(g['floor'][0]).is_valid,a
    o.append(f'<path id="{i("floor")}" data-layer="floor-L0" class="rm-f-floor_field" fill-rule="evenodd" d="{D(g["floor"])}"/>')
    for pre,cls,x,tag,c in g['walls']:
        if tag=='polygon' and c[0]==c[-1]: c=c[:-1]
        o.append(f'<{tag} id="{i(pre)}" data-layer="{'walls-hidden' if x==' HID' else 'walls'}" class="{cls}"{x.replace(' HID','')} points="{S(c)}"/>')
    for f,es in g['l1']:
        o.append(f'<path id="{i("floor")}" data-layer="floor-L1" class="rm-f-floor_built" d="{D([f])}"/>')
        for e in es: o.append(f'<polyline id="{i("wall")}" data-layer="walls" class="rm-s-wall_built" points="{S(e)}"/>')
    o.append('</g>')
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t.replace('</svg>','\n'.join(o)+'\n</svg>'))
