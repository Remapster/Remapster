import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
d=lambda pts,z=False:'M'+' L'.join(f'{x} {y}' for x,y in pts)+(' Z' if z else '')
m=lambda pts:[(1964-x,y) for x,y in pts][::-1]
def area(p): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
# north path wall, from the causeway's west side round to its east side
path=P("934,902 942,898 949,888 947,878 936,871 924,864 915,862 914,848 938,828 945,808 945,790 942,770 938,750 938,710 933,695 933,672 915,654 894,653 880,637 878,600 880,578 896,560 896,502 915,500 935,483 937,464 952,450 975,448 991,444 1008,461 1048,462 1050,502 1081,540 1081,560 1065,578 1065,598 1068,618 1064,636 1049,648 1030,655 1010,672 1010,695 1006,710 1006,752 1002,775 1004,795 1016,826 1010,846 1012,870 1002,871 996,880 1000,890 1013,890 1030,903")
rimW=P("921,1150 900,1150 894,1158 881,1170 849,1178 842,1206 818,1222 804,1248 778,1265 783,1290 776,1320 782,1349 773,1376 778,1404 793,1425 801,1453 825,1470 834,1498 858,1510 877,1532 930,1546 957,1547 957,1586")
rimE=m(rimW)              # starts at the recess, ends at 1043,1150
knob=P("934,1140 944,1152 942,1165 946,1177 934,1173 920,1177 924,1165 921,1150")
# rim of the east side has one more point, where the low ground's edge ends
i=rimE.index((1115,1178)); rimEw=rimE[:i+1]+[(1098,1174)]+rimE[i+1:]
arena=rimW+rimE+knob[::1][0:0]
arena=rimW+rimEw+m(knob)[0:0]
kE=[(1964-x,y) for x,y in knob]
arena=rimW+rimEw+kE[::-1][1:7]+knob[1:7]
# low ground
shW=P("780,960 816,960 838,974 875,979 915,975 934,962")
clW=P("780,922 815,922 830,932 834,946 848,951 858,944 866,932 898,922 906,927 925,934 934,930")
shE=P("1030,943 1088,945 1104,955 1128,960 1166,960")
clE=P("1030,928 1042,921 1056,930 1068,913 1104,921 1166,918")
clus=P("816,960 803,988 818,1006 847,1013 846,1038 854,1055 849,1074 860,1082 872,1082 886,1076 899,1060 909,1059 934,1040")
westE=P("780,960 777,990 784,1030 793,1065 786,1090 780,1118 789,1138 802,1131 816,1133 826,1147 823,1162 849,1178")
eastE=P("1166,960 1169,1000 1163,1046 1152,1052 1132,1049 1117,1070 1120,1094 1115,1110 1106,1122 1093,1138 1096,1150 1098,1174")
D=P("1030,974 1047,973 1061,986 1066,1003 1085,1002 1103,1013 1114,1016 1112,1034 1116,1047 1104,1061 1096,1074 1102,1094 1092,1111 1083,1121 1070,1116 1060,1100 1056,1090 1060,1078 1046,1073 1030,1070")
A=P("795,1046 810,1032 827,1025 836,1030 838,1055 832,1078 826,1082 814,1077 800,1067")
B=P("876,1093 892,1088 911,1089 913,1104 907,1120 892,1128 877,1121 871,1106")
C=P("818,1113 828,1103 843,1099 857,1106 861,1119 853,1131 838,1134 824,1127")
southW=rimW[rimW.index((849,1178))::-1]   # 849,1178 up to 921,1150
southE=rimEw[rimEw.index((1098,1174)):]
# clockwise: west part (below cluster), then under the causeway, then the east part
low=westE[1:][::-1]+[(780,960)]+clus+[(934,962),(1030,943)]+shE[1:]+eastE[1:]+southE[1:]+[(1030,1140),(934,1140)]+southW[::-1][0:-1]
def hole(p): return d(p if area(p)*area(low)<0 else p[::-1],True)
# rocks of the east side as holes: both close along the causeway's side
lowd=d(low,True)+' '+' '.join(hole(p) for p in (A,B,C,D))
F='rm-f-floor_field'; W='rm-s-wall'
def f(l,dd,u=''): return f'<path id="auto" data-layer="{l}" class="{F}" d="{dd}"{u}/>'
def w(p,z=False,u=False): return f'<path id="auto" data-layer="walls" class="{W}" d="{d(p,z)}"'+(' data-unreached="1"' if u else '')+'/>'
G={
('low-ground','Low ground'):[f('floor-L0',lowd),
  f('floor-L0',d(clW+shW[::-1],True)), f('floor-L0',d(clE+shE[::-1],True))]
  +[w(p,u=True) for p in (clW,shW,clE,shE,clus,[clW[0]]+westE,[clE[-1]]+eastE,D)]
  +[w(p,True,True) for p in (A,B,C)],
('north-path','North path'):[f('floor-L0',d(path+[(1030,920),(934,920)],True)),w(path)],
('causeway','Causeway'):[f('floor-L1',d([(934,902),(1030,903),(1030,1140),(1020,1152),(944,1152),(934,1140)],True)),
  w([(934,902),(934,930),(934,962),(934,1040),(934,1140)]),w([(1030,903),(1030,928),(1030,943),(1030,1140)])],
('arena','Arena'):[f('floor-L0',d(arena,True)),w(rimW+rimEw),w(knob,True),w(kE,True)],
}
s=open('drawing.svg').read()
n=0;out=''
for (i,nm),els in G.items():
    out+=f'<g id="{i}" data-name="{nm}">\n'
    for e in els:
        n+=1; k='floor' if 'data-layer="floor' in e else 'wall'
        out+=e.replace('id="auto"',f'id="{k}-{n}"')+'\n'
    out+='</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',out+'</svg>'))
