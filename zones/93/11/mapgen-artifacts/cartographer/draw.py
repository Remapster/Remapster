import re
F='rm-f-floor_field'; W='rm-s-wall'
def p(s): return [tuple(map(int,q.split(','))) for q in s.split()]
def d(pts,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
# outer side of the west tunnel, up the cavern's west wall, to the pool
west=p('921,1024 921,1010 924,1002 931,995 938,988 947,985 981,986 986,982 989,975 990,957 993,951 993,942 996,936 1000,930 1006,930')
shore=p('1006,930 1002,933 999,940 999,946 1012,951 1037,953 1044,950 1052,941')
east=p('1052,941 1055,946 1057,956 1058,968 1062,974 1063,981 1067,986 1101,986 1105,981 1111,976 1133,976 1140,982 1142,989 1142,1000 1139,1005 1132,1009 1116,1011 1110,1009 1104,1000 1081,997 1066,998 1060,1005 1059,1017 1056,1030 1056,1041 1047,1050 1043,1054 1027,1058 1018,1056 1006,1056 998,1062 999,1079 998,1096 1001,1104 1009,1112 1015,1114 1039,1113 1046,1116 1060,1129 1063,1139 1062,1152')
inner=p('934,1024 935,1010 946,999 952,997 979,997 984,1000 986,1009 990,1015 990,1030 993,1038 993,1049 987,1063 986,1085 986,1101 988,1111 996,1117 1003,1124 1010,1126 1037,1126 1049,1138 1051,1145 1051,1152')
cleftw=p('1006,930 1010,934 1014,932 1017,927 1019,920 1022,914')
clefte=p('1029,915 1028,922 1031,929 1031,935 1034,937 1039,937 1041,931 1045,928 1050,931 1054,936 1052,941')
floor=west+shore[1:]+east[1:]+inner[::-1]
wctx=p('921,1024 934,1024 934,1036 931,1043 924,1050 914,1057 907,1046 915,1040 920,1033')
sctx=p('1051,1152 1062,1152 1062,1186 1051,1186')
def e(i,l,c,q,z=False): return f'<path id="{i}" data-layer="{l}" class="{c}" d="{d(q,z)}"/>\n'
g=lambda i,n,b:f'<g id="{i}" data-name="{n}">\n{b}</g>\n'
body=g('cavern','Cavern',e('floor-1','floor-L0',F,floor,True)+e('wall-tac516','walls',W,west)+e('wall-tc92cc','walls',W,inner)+e('wall-tfafaf','walls',W,east))
body+=g('pool','Pool',e('wall-1','walls',W,shore)+e('wall-2','walls',W,cleftw)+e('wall-3','walls',W,clefte))
body+=g('west-passage','West Passage',e('floor-2','context',F,wctx,True))
body+=g('south-passage','South Passage',e('floor-3','context',F,sctx,True))
body=body.replace('id="floor-3"','id="floor-3" data-covered="yes"')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
