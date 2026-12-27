import re,sys
from lxml import etree
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
def P(s): return [tuple(map(int,m)) for m in re.findall(r'(\d+),(\d+)',s)]
# --- long lines, exit to exit
A=P("""713,998 717,1003 724,1010 735,1018 760,1019 776,1020 788,1029 796,1041 799,1062 798,1095 790,1107 778,1119 785,1130 794,1139 806,1142
 850,1142 858,1146 859,1167 868,1179 878,1187 904,1188 908,1198 906,1206 911,1215 920,1220 938,1220 941,1211 947,1200 952,1199""")
B1=P("""952,1188 944,1177 934,1172 922,1163 910,1166 898,1172 885,1170 878,1165 877,1148 882,1134 883,1116 881,1100 883,1080 884,1062 878,1048 876,1036 878,1006
 883,999 906,999 915,1004 915,1036 921,1042 928,1053 929,1074 927,1096 916,1108 910,1117 924,1132 966,1133 973,1122 971,1107 964,1100 948,1098 941,1090
 941,1048 934,1036 928,1026 929,985 928,957 933,948 940,938 941,918 940,896 945,887 960,884 967,881 973,873 1000,873
 1003,882 1030,883 1036,888 1038,903 1034,914 1026,918 1006,917 996,907 990,916 980,929 968,944 958,954 957,1021 960,1036 971,1044 983,1058 996,1070 1008,1067 1028,1067 1037,1074""")
S1=P("""1037,1102 1031,1107 1007,1106 1002,1114 991,1123 981,1131 980,1158 985,1166 1003,1165 1011,1158 1012,1146 1018,1140 1031,1138 1038,1133 1046,1136 1049,1146
 1048,1160 1040,1173 1030,1186 1004,1187 982,1193 973,1200 971,1212 975,1222 984,1232 992,1260 1002,1260 1008,1254 1015,1254 1020,1258 1030,1258 1035,1253 1041,1253 1046,1258 1058,1258 1065,1234
 1073,1229 1103,1229 1111,1234 1119,1257 1131,1258 1137,1253 1143,1253 1148,1258 1158,1258 1162,1253 1168,1253 1173,1260 1185,1260 1191,1233 1201,1227 1204,1217
 1209,1204 1208,1184 1198,1178 1182,1177 1174,1182 1166,1189 1118,1191 1110,1195 1104,1207 1091,1211 1056,1209 1044,1196 1045,1189 1056,1175 1063,1160 1062,1143 1067,1134
 1074,1133 1085,1139 1095,1138 1101,1130 1101,1114 1092,1107 1056,1107 1050,1102""")
B2=P("""1050,1074 1055,1068 1061,1061 1062,1045 1052,1036 1044,1024 1032,1013 1030,975 1045,957 1062,944 1062,921 1052,911 1051,887 1056,878 1093,874 1101,884 1102,908 1108,926 1105,938 1092,948
 1079,948 1071,945 1055,957 1044,970 1041,1006 1050,1022 1063,1035 1071,1040 1081,1036 1097,1037 1107,1048 1110,1061 1116,1070 1114,1093 1107,1102 1119,1114 1129,1121 1159,1120 1163,1126 1165,1139 1190,1139
 1200,1132 1230,1131 1236,1128 1254,1125 1265,1111 1265,1076 1255,1060 1257,1042 1262,1034 1262,1012 1269,1003 1276,997""")
C=P("""1276,988 1268,977 1258,973 1256,959 1246,945 1204,943 1198,947 1190,961 1175,974 1174,1002 1182,1016 1195,1029 1201,1040 1234,1040 1238,1045 1238,1074 1246,1079 1247,1100 1241,1106
 1201,1107 1191,1113 1171,1112 1161,1102 1137,1099 1132,1090 1135,1073 1140,1070 1164,1069 1176,1056 1179,1037 1171,1022 1160,1012 1158,986 1161,971 1171,962 1179,949 1177,931 1167,917 1155,914 1128,916 1120,909 1118,884
 1113,871 1115,860 1120,850 1119,825 1118,807 1124,800 1131,800 1142,808 1160,813 1167,823 1165,838 1158,846 1146,848 1140,857 1141,868 1148,874 1168,874 1183,878 1190,876 1198,866 1206,862 1227,862 1235,867 1242,876 1252,879
 1275,877 1285,875 1292,868 1294,867""")
D=P("""1294,857 1286,846 1272,843 1265,837 1266,823 1275,812 1318,811 1330,790 1331,768 1326,754 1315,738 1302,738 1295,746 1246,746 1241,738 1228,738 1218,742 1196,739 1187,741 1182,751 1178,771
 1156,771 1134,765 1120,765 1111,770 1100,780 1088,797 1071,797 1065,783 1048,768 999,768 984,783 978,797 942,797 937,788 931,779 918,776 909,780 904,787 889,787 883,781 882,768 886,757 888,744
 886,728 877,720 864,719 853,725 845,732 815,732 802,741 797,752 799,782 795,793 784,808 780,825 782,845 789,860 798,876 800,890 800,935 795,949 780,962 765,966 735,967 724,979 717,986 713,987""")
# --- closed
H1=P("""814,752 821,748 851,748 864,756 871,764 872,778 860,791 847,803 844,812 846,832 852,838 860,839 865,852 866,862 872,872 872,915 865,930 863,945 857,953 848,956 846,976 844,990 846,1020 851,1029 861,1031
 866,1044 872,1062 872,1088 868,1108 859,1115 842,1111 824,1109 816,1099 814,1080 814,1044 808,1024 801,1014 801,975 806,963 813,953 814,895 813,878 818,866 817,856 808,846 807,819 817,808 818,797 813,783""")
I2=P("""980,807 942,807 928,810 916,812 890,812 881,817 877,832 879,852 884,870 884,922 878,938 878,976 884,985 909,985 915,978 915,949 923,942 928,930 928,908 925,890 919,883 914,874 917,859 922,852 966,851 973,857 973,862 1000,862
 1004,851 1007,840 1013,831 1036,829 1044,837 1052,847 1093,846 1101,839 1105,825 1105,805 1111,793 1122,785 1140,785 1154,789 1174,789 1184,802 1194,814 1206,823 1225,823 1236,816 1244,804 1260,791 1307,791 1311,783
 1310,763 1303,755 1296,753 1251,753 1252,768 1251,778 1246,785 1244,796 1234,805 1201,805 1193,795 1189,783 1178,780 1150,779 1142,775 1125,773 1114,778 1103,788 1090,807 1069,807 1058,814 1045,818 1028,812 1014,812 1002,818 991,815""")
built=[box(940,794,980,809),box(970,860,1002,875),box(1245,744,1297,755),box(1069,763,1179,809)]
def isb(a,b): return any(x.covers(Point(a)) and x.covers(Point(b)) for x in built)
W=etree.parse('walls.svg').getroot();T={}
for e in W.iter():
    i=e.get('id') if isinstance(e.tag,str) else None
    if i and i.startswith('wall-t') and e.get('data-trim',e.get('data-layer',''))is not None:
        s=e.get('points') or e.get('d')
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*',s)];p=list(zip(n[::2],n[1::2]))
        if len(p)>1:T[i]=LineString(p)
def near(a,b):
    m=[LineString([a,b]).interpolate(t,normalized=True) for t in(.1,.5,.9)]
    r=[(max(l.distance(q) for q in m),i) for i,l in T.items()]
    r=[x for x in r if x[0]<7]
    return min(r)[1] if r else None
used=set();out={k:[] for k in ['ground','bridges','covered-ways','huts','exits']};n=[0]
def el(g,layer,cls,pts=None,d=None,id=None,extra=''):
    if id is None: n[0]+=1; id=('floor-' if 'floor' in layer or layer=='context' else 'wall-')+str(n[0])
    if d is None and pts[0]==pts[-1]: d='M'+' L'.join(f'{x},{y}' for x,y in pts[:-1])+' Z'
    s=f'd="{d}"' if d else 'points="'+' '.join(f'{x},{y}' for x,y in pts)+'"'
    out[g].append(f'<{"path" if d else "polyline"} id="{id}" class="{cls}" data-layer="{layer}" {s}{extra}/>')
def draw(p):
    seg=[[isb(a,b),None if isb(a,b) else near(a,b),[a,b]] for a,b in zip(p,p[1:])]
    runs=[]
    for b,t,s in seg:
        if runs and runs[-1][0]==b and (t is None or runs[-1][1] in(None,t)) : runs[-1][2].append(s[1]); runs[-1][1]=runs[-1][1] or t
        else: runs.append([b,t,list(s)])
    ch=True
    while ch:   # short runs join their natural neighbour
        ch=False
        for i,r in enumerate(runs):
            if not r[0] and LineString(r[2]).length<45:
                for j in(i-1,i+1):
                    if 0<=j<len(runs) and not runs[j][0]:
                        a,b=(runs[j],r) if j<i else (r,runs[j])
                        k=max((r,runs[j]),key=lambda z:LineString(z[2]).length)[1]
                        runs[min(i,j):max(i,j)+1]=[[False,k,a[2]+b[2][1:]]];ch=True;break
                if ch:break
    for b,t,s in runs:
        id=t if t and t not in used else None
        if id: used.add(id)
        el('bridges' if b else 'ground','walls','rm-s-wall_built' if b else 'rm-s-wall',s,id=id)
def ds(poly):
    return ' '.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(r.coords)[:-1])+' Z' for r in [poly.exterior,*poly.interiors])
main=Polygon(A[::-1]+[*D[::-1]][:0]+[]) if 0 else None
# ground: outer ring runs A reversed.. joined over the mouths
outer=A+B1+B2+C+D
ground=Polygon(outer,[H1,I2]); south=Polygon(S1)
print('valid',ground.is_valid,south.is_valid)
br=[Polygon(P("942,797 978,797 980,807 942,807")),Polygon(P("1246,746 1295,746 1296,753 1251,753")),
 Polygon(P("1071,797 1088,797 1100,780 1111,770 1120,765 1134,765 1156,771 1178,771 1178,780 1150,779 1142,775 1125,773 1114,778 1103,788 1090,807 1069,807"))]
lift=Polygon(P("961,862 1000,862 1000,873 961,873"))
g2=ground.difference(unary_union(br+[lift]))
gs=[g for g in getattr(g2,'geoms',[g2]) if g.area>30]
yard=[g for g in gs if g.distance(Point(945,868))<1]
# the yard floor goes on under the lift's platform
for g in gs:
    if g in yard: g=unary_union([g,Polygon(P("960,862 973,862 973,873 960,873"))])
    el('ground','floor-L0','rm-f-floor_field',d=ds(g))
el('ground','floor-L0','rm-f-floor_field',d=ds(south))
for b in br: el('bridges','floor-L0','rm-f-floor_built',d=ds(b))
el('bridges','floor-L1','rm-f-floor_built',d=ds(lift),extra=' data-name="lift"')
for l in(A,B1,S1,B2,C,D,H1+H1[:1],I2+I2[:1]): draw(l)
for l in("961,862 973,862","961,873 973,873"): el('bridges','walls','rm-s-wall_built',P(l))
# covered ways: two sides, then the way past the exit
def cov(a,b):
    a,b=P(a),P(b); el('covered-ways','floor-L0','rm-f-paper',a+b[::-1]+a[:1])
    for s in(a,b): el('covered-ways','walls','rm-s-trail',s)
cov("1037,1074 1037,1102","1050,1074 1050,1102")
cov("713,987 698,987 685,991","713,998 698,998 685,1002")
cov("1294,857 1322,857 1335,855","1294,867 1322,867 1335,865")
cov("1276,988 1310,987 1324,990","1276,997 1310,998 1324,1001")
el('covered-ways','floor-L0','rm-f-paper',P("952,1188 982,1191 982,1204 973,1200 952,1199 952,1188"))
el('covered-ways','walls','rm-s-trail',P("952,1188 984,1193")); el('covered-ways','walls','rm-s-trail',P("952,1199 973,1200"))
el('covered-ways','walls-hidden','rm-s-trail',P("984,1193 994,1200 1004,1205 1022,1207")); el('covered-ways','walls-hidden','rm-s-trail',P("973,1200 988,1208 1002,1216 1022,1218"))
over=south.intersection(Polygon(P("960,1185 984,1185 996,1198 1024,1204 1024,1221 1000,1219 960,1206")))
el('covered-ways','floor-L1','rm-f-floor_field',d=ds(over),extra=' data-name="terrace over the tunnel"')
def ctx(s):
    p=P(s);u=p[0]==(982,1191);el('exits','context','rm-f-floor_field' if u else 'rm-f-paper',p+p[:1],extra=' data-covered="yes"')
ctx("685,991 672,998 660,1002 660,1012 672,1008 685,1002")
ctx("1335,855 1350,845 1366,841 1382,840 1382,850 1366,851 1352,855 1335,865")
ctx("1324,990 1338,998 1352,1005 1368,1006 1368,1016 1350,1013 1336,1007 1324,1001")
ctx("982,1191 994,1200 1004,1205 1022,1207 1022,1218 1002,1216 988,1208 973,1200 982,1204")
# huts: laid floor, straight walls, open at the gangway
import math
def hut(name,cx,cy,r,rot,doors):
    ring=[(cx+r*math.cos(math.radians(rot+22.5+45*k)),cy+r*math.sin(math.radians(rot+22.5+45*k))) for k in range(8)]
    ring=[(round(x),round(y)) for x,y in ring]
    el('huts','floor-L0','rm-f-floor_built',ring+ring[:1])
    line=LineString(ring+ring[:1])
    gap=unary_union([LineString([(cx,cy),(cx+30*math.cos(math.radians(a)),cy+30*math.sin(math.radians(a)))]).buffer(4,cap_style=2) for a in doors])
    from shapely.ops import linemerge
    m=line.difference(gap);m=linemerge(m) if m.geom_type!='LineString' else m
    for l in getattr(m,'geoms',[m]): el('huts','walls','rm-s-wall_built',[(round(x),round(y)) for x,y in l.coords])
hut('n',1152,940,13,0,[180]);hut('s',1152,1043,13,0,[180]);hut('m',1069,992,13,0,[0]);hut('e',1252,992,13,0,[180,0])
hut('ne',1258,857,13,15,[195,15]);hut('se',1187,1198,13,-30,[150])
src=open('scratch/base.svg').read()
names={'ground':'Fort Ghelsba','bridges':'Bridges and lift','covered-ways':'Covered ways','huts':'Big huts','exits':'Ways past the exits'}
body=''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in out.items())
open('out/drawing.svg','w').write(src.replace('</svg>',body+'</svg>'))
print(len(used),'traced ids;',{k:len(v) for k,v in out.items()})
