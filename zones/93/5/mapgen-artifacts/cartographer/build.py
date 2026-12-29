"""r0 only: out/drawing.svg is edited in place since r1. Do not run again: it doubles every shape."""
raise SystemExit("r0 only")
import re
from pathlib import Path
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
P=Path(__file__).resolve().parent.parent
T=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
# natural walls, traced and simplified
W={
'wall-tcaabe':T('768,1114 790,1114 813,1120 836,1117 856,1112 866,1112 883,1116 908,1119 917,1118 922,1113 922,1078 919,1065 914,1052 902,1040 906,1024 902,1012 906,1000 903,990 906,982 902,971 906,960 903,944 915,933 919,920 921,911 922,885 923,877 927,871 936,863 947,858 973,859 986,865 1001,864 1015,858 1024,858'),
'wall-ta010c':T('1024,870 1010,872 999,878 999,910 1001,931 1008,931 1014,936 1020,939 1025,945 1033,945'),
'wall-t11174':T('1033,945 1043,943 1052,948 1056,954 1060,955 1063,951 1068,935 1072,929 1079,924 1095,919 1106,903 1107,873 1108,855 1113,848 1142,850 1149,858 1154,857 1167,851 1192,847 1196,855 1199,878 1197,889 1197,901 1208,921 1227,923 1240,908 1242,896'),
'wall-t2437b':T('1255,896 1255,909 1263,915 1267,925 1267,938 1265,942 1254,949 1255,986 1253,1002 1255,1031 1253,1043 1244,1055 1236,1061 1211,1062 1190,1056 1175,1056 1161,1062 1141,1062 1126,1075 1126,1109 1108,1124 1092,1126 1074,1128 1062,1134 1061,1152 1063,1162 1072,1175 1072,1195 1062,1205 1047,1207 1041,1200 1037,1179 1040,1172 1048,1169 1050,1155 1050,1134 1036,1127 1006,1126 1002,1133 999,1145 998,1163 992,1177 981,1190 939,1190 914,1184 889,1187 870,1194 870,1216'),
'wall-t9bab4':T('857,1216 857,1199 856,1192 847,1188 813,1184 803,1173 800,1167 798,1154 799,1137 795,1127 768,1127'),
}
I={
'wall-1':T('987,910 986,894 985,877 972,872 956,871 948,872 937,882 934,907 930,924 929,934 938,934 946,935 956,936 963,932 972,933 977,930 985,931 989,931'),
'wall-te9f76':T('987,1069 986,1093 988,1101 994,1112 992,1127 986,1142 986,1149 983,1166 977,1173 970,1178 935,1178 928,1167 928,1133 934,1110 934,1085 931,1058 929,1050 938,1050 946,1048 956,1048 963,1052 973,1051 978,1054 983,1053 989,1053'),
'wall-tec8cb':T('1056,999 1095,999 1115,1005 1151,1005 1161,1007 1176,1018 1178,1025 1178,1042 1163,1049 1140,1050 1134,1038 1110,1038 1101,1050 1080,1049 1077,1033 1074,1027 1067,1022 1056,1018'),
'wall-t2f5fe':T('1001,1053 999,1076 999,1097 1002,1107 1008,1115 1033,1114 1051,1121 1062,1121 1080,1114 1096,1113 1111,1103 1115,1088 1116,1075 1098,1062 1084,1062 1074,1057 1068,1049 1064,1034 1060,1030 1056,1030 1056,1043 1050,1049 1039,1050 1024,1048 1012,1048 1007,1052'),
'wall-t76ad7':T('1071,961 1076,954 1080,936 1091,936 1111,943 1131,941 1133,935 1133,896 1135,886 1144,873 1150,870 1160,871 1171,887 1171,933 1177,944 1206,942 1213,936 1229,934 1242,949 1242,1027 1243,1034 1232,1046 1205,1048 1191,1043 1190,1021 1197,1013 1199,1001 1199,985 1188,979 1115,979 1095,986 1062,986 1056,984 1055,976 1056,964 1062,964'),
}
pillar=T('846,1134 853,1134 855,1138 851,1143 846,1141 844,1138')
outer=[]
for k in W:
    outer+= [p for p in W[k] if not outer or p!=outer[-1]]
region=Polygon(outer)
for r in I.values(): region=region.difference(Polygon(r))
region=region.difference(Polygon(pillar))
pg=lambda s:Polygon(T(s))
deck=region&box(890,934,938,1050)
abN=region&pg('985,931 986,940 990,945 1000,945 1006,942 1008,937 1008,931 1001,931 1001,929 989,929 989,931')
abN=abN&box(980,931,1010,946)
abS=region&pg('983,1053 983,1049 990,1042 1000,1042 1004,1047 1007,1052 1001,1053')
landing=pg('1021,973 1037,973 1037,984 1036,984 1036,996 1028,996 1028,1003 1030,1003 1030,1015 1014,1015 1014,1007 1010,1007 1010,998 1008,992 1005,987 1005,981 1010,977 1019,977 1021,975')
terrN=(region&box(1033,940,1056,984)).difference(landing)
terrS=region&box(1030,1003,1056,1037)
upper=pg('1036,984 1056,984 1056,1003 1028,1003 1028,996 1036,996')
covered=box(1041,984,1050,1003)
field=region
for b in (deck,abN,abS,landing,terrN,terrS,upper): field=field.difference(b)
def polys(g):
    return [q for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>2]
def dd(g):
    o=[]
    for q in polys(g):
        q=orient(q)
        for r in [q.exterior,*q.interiors]:
            c=[]
            for x,y in r.coords[:-1]:
                p=(round(x),round(y))
                if not c or c[-1]!=p: c.append(p)
            o.append('M'+' L'.join(f'{x},{y}' for x,y in c)+' Z')
    return ' '.join(o)
n={'floor':0,'wall':10,'ledge':0}
G={}
def add(g,xml): G.setdefault(g,[]).append(xml)
def nid(k): n[k]+=1; return f'{k}-{n[k]}'
def fl(g,geom,layer,cls,extra=''): add(g,f'<path id="{nid("floor")}" class="{cls}" data-layer="{layer}"{extra} d="{dd(geom)}"/>')
def ln(g,pts,cls='rm-s-wall_built',id=None,close=False,layer='walls',k='ledge'):
    add(g,f'<path id="{id or nid(k)}" class="{cls}" data-layer="{layer}" d="M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')+'"/>')
F,B,N='rm-f-floor_field','rm-f-floor_built','rm-s-wall'
# ways to the other maps
for d in ('768,1114 768,1127 732,1127 732,1114','1024,858 1060,858 1060,870 1024,870','1242,896 1242,860 1255,860 1255,896','857,1216 870,1216 870,1252 857,1252'):
    fl('caves',pg(d),'context',F,' data-covered="no"')
fl('caves',field,'floor-L0',F)
for k,p in W.items(): ln('caves',p,N,k)
for k,p in I.items(): ln('caves',p,N,k,True)
ln('caves',pillar,N,None,True,k='wall')
for g in (abN,abS): fl('hall',g,'floor-L0',B)
fl('hall',deck,'floor-L0',B)
fl('hall',box(990,945,1000,1042),'floor-L1',B)
ln('hall',T('938,934 938,1050'),id='ledge-te9f76')
gates=[T('938,948 925,947 918,940'),T('938,960 924,958 914,952'),T('938,986 914,986'),T('938,998 914,998')]
gates+=[[(x,1984-y) for x,y in g] for g in gates[:2]]
for g in gates: ln('hall',g,'rm-s-trail',k='wall',layer='walls-hidden')
ln('hall',T('985,931 986,940 990,945 990,1042 983,1049 983,1053'),id='wall-t7360f')
ln('hall',T('1008,931 1008,937 1006,942 1000,945 1000,1042 1004,1047 1007,1052'),id='wall-tf2378')
ln('hall',T('990,945 1000,945'),layer='walls-hidden',k='wall')
ln('hall',T('990,1042 1000,1042'),layer='walls-hidden',k='wall')
ln('hall',T('938,947 954,947 963,948 971,947 975,942 976,936 977,930'),N,'ledge-tdcdd4')
ln('hall',T('938,962 950,961 958,960 966,960 973,962 982,970 982,976 973,984 965,984 954,985 945,986 938,986'),N,'ledge-t9d680')
ln('hall',T('938,998 945,997 954,999 965,1000 973,1000 979,1004 982,1008 981,1016 973,1021 965,1024 957,1023 938,1022'),N,'ledge-t86e64')
ln('hall',T('938,1037 954,1037 963,1036 971,1037 975,1041 976,1047 978,1054'),N,'ledge-t5ec91')
H='east-terraces'
fl(H,landing,'floor-L0',B); fl(H,terrN,'floor-L0',B); fl(H,terrS,'floor-L0',B)
fl(H,covered,'floor-L0','rm-f-paper'); fl(H,upper,'floor-L1',B)
ln(H,T('1033,945 1033,973'),id='ledge-t11174')
ln(H,T('1021,999 1021,973 1037,973 1037,984'))            # landing at 16
ln(H,T('1021,977 1010,977 1005,981 1005,987 1008,993'),id='ledge-tf3962')
ln(H,T('1014,999 1014,1015 1030,1015 1030,1003'),id='ledge-t8fdcd')
ln(H,T('1036,991 1036,984 1056,984'))                     # upper terrace, north
ln(H,T('1028,987 1028,1003 1056,1003'))                   # upper terrace, west and south
ln(H,T('1025,1015 1023,1022 1023,1030 1027,1035 1031,1037 1034,1042 1036,1047 1039,1050'),N,'ledge-tae2eb')
ln(H,T('1031,1037 1056,1037'),id='ledge-t3b8c8')
for x in (1041,1050): ln(H,[(x,984),(x,1003)],'rm-s-trail',k='wall')
src=(P/'drawing.svg').read_text()
names={'caves':'Caves and tunnels','hall':'Great hall','east-terraces':'East terraces'}
body='\n'.join(f'<g id="{g}" data-name="{names[g]}">\n'+'\n'.join(G[g])+'\n</g>' for g in names)
(P/'out/drawing.svg').write_text(src.replace('</svg>',body+'\n</svg>'))
print(region.is_valid,region.geom_type,[len(polys(g)) for g in (field,deck,abN,abS,terrN,terrS)])
