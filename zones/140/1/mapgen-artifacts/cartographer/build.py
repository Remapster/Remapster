import re,collections
from shapely.geometry import LineString,Polygon,Point,MultiPolygon
from shapely.ops import polygonize,unary_union
from shapely import set_precision
def pts(s): return [tuple(map(int,p.split(','))) for p in s.split()]
L=[] # name, area, class, layer, pts, closed, extra
def ln(name,area,s,cls='rm-s-wall',layer='walls',closed=False,**ex):
    L.append((name,area,cls,layer,pts(s),closed,ex))
W='rm-s-wall';B='rm-s-wall_built';T='rm-s-trail';E='rm-s-water_edge'
# ---- north-west camp and the west camp
ln('b-west','west-camp','724,984 727,966 724,953 734,936 738,923 732,910 727,899 726,887 731,876 742,864 758,862 766,858 775,858 784,864 794,858 806,863 816,858 835,858 858,864 869,876 874,888 874,904 887,917 906,917 915,907 919,900 919,881 921,873 917,862 917,850 920,838')
ln('a-west','north-camp','920,838 918,824 912,816 897,809 884,808 876,803 870,787 858,773 852,755 841,746 826,742 812,730 796,723 790,714 789,702 792,691 788,676 791,664 806,660 820,663 836,661 850,667 858,683 868,697 876,717 888,727 900,728 914,719 923,698 934,685 941,668 950,662 964,662 973,658')
ln('a-cave','north-camp','973,658 986,639 992,641 983,667',T)
ln('a-path-n','north-camp','983,667 990,672 1002,671 1014,661 1026,655 1038,657 1054,666 1070,663 1095,665')
ln('p-n','upper-path','1095,665 1107,660 1122,664 1138,661 1157,661 1165,673 1182,677 1192,692 1195,714 1186,719')
ln('p-s','upper-path','1178,719 1172,716 1176,704 1170,687 1161,681 1145,681 1122,683 1112,677 1095,682')
ln('a-east','north-camp','1095,682 1085,683 1060,681 1040,681 1018,681 1008,690 1003,704 1005,717 1019,726 1034,726 1046,732 1056,744 1059,760 1062,768 1058,780 1054,796 1046,805 1034,811 1021,810 1015,799 1009,797')
ln('a-spur','north-camp','999,787 990,783 982,777 980,762 975,751 963,743 950,748 938,758 936,768 939,777')
ln('a-cave2','north-camp','939,777 945,784 962,794 958,800 930,793',T)
ln('b-east','west-camp','930,793 929,812 937,823 935,841 938,851 931,857 932,869 939,880 942,893 941,905 934,915 930,922 931,929')
ln('b-east2','west-camp','931,941 934,952 938,964 946,970 958,970')
ln('b-ledge','west-camp','744,988 748,981 764,966 808,965 826,965 834,972 853,974')
ln('b-ledge2','west-camp','884,986 884,971 913,970 926,975 945,979 960,980 970,981 980,980')
ln('b-mound','west-camp','733,912 742,915 748,921 751,930 754,937 751,942 743,946 729,945')
# ---- plateau
ln('pl-s','plateau','958,970 968,972 980,980 992,986 1005,989 1027,989 1035,996 1036,1005 1045,1015')
ln('pl-sw','plateau','1045,1015 1051,1019 1052,1032 1058,1032')
ln('pl-w','plateau','958,970 950,966 946,956 942,940 943,916 950,904 950,880 966,884 976,885 986,882 993,868 1002,862 1010,857 1028,857 1032,876 1042,887 1056,891 1075,889 1106,888 1114,882')
ln('pl-e','plateau','1121,887 1122,898 1115,914 1118,930 1118,968 1115,988 1110,1002 1113,1013 1116,1028 1130,1030 1144,1034 1138,1037 1121,1037 1095,1031 1069,1031')
ln('hut-e','plateau','1075,1000 1082,1006 1082,1018 1074,1026 1069,1026',B)
ln('hut-w','plateau','1059,1026 1054,1018 1054,1006 1062,998 1066,998',B)
ln('cave-h','low-ground','1036,1005 1059,998 1064,1003 1045,1015',T)
# ---- tunnels
ln('t-s','plateau-tunnels','931,941 945,937 974,941 990,946 1010,948 1034,944 1069,948 1083,941 1082,922 1083,911 1078,905 1057,902 1056,893 1062,882 1071,880 1074,865 1092,862 1115,870',T)
ln('t-n','plateau-tunnels','931,929 960,929 984,932 979,920 980,906 974,886 963,873 962,866 967,857 966,845 969,839 976,841 980,857 986,857 984,820 988,809 999,793 999,787',T)
ln('t-ne','plateau-tunnels','1009,797 996,814 994,838 998,853 1008,858 1030,858 1040,848 1045,842 1056,846 1074,846 1092,853 1113,858',T)
ln('t-in','plateau-tunnels','987,892 985,878 992,875 999,880 1006,878 1012,870 1030,869 1038,883 1044,893 1043,902 1032,908 1031,917 1040,921 1049,924 1049,933 1031,936 1019,933 1018,916 1010,910 990,907',T,closed=True)
ln('nt-w','north-tunnel','1116,720 1116,698 1121,674 1135,648 1133,634 1126,634',T)
ln('nt-e','north-tunnel','1125,722 1125,689 1133,672 1142,657 1145,638 1142,624',T)
ln('nt-room','north-tunnel','1142,624 1144,602 1138,588 1122,584 1108,586 1097,594 1094,606 1097,622 1106,632 1118,635 1126,634')
# ---- low ground
ln('g-ridge','low-ground','1147,782 1148,800 1149,836')
ln('g-ridgeh','low-ground','1149,836 1147,848 1144,856',W,'walls-hidden')
ln('g-nw','low-ground','1115,870 1119,875')
ln('g-nwh','low-ground','1119,875 1127,879',W,'walls-hidden')
ln('g-w','low-ground','1127,879 1134,887 1133,900 1121,915 1122,922 1129,932 1135,944 1134,970 1132,984 1126,994 1115,1006 1113,1013')
ln('g-n','low-ground','1113,858 1126,851 1129,838 1133,818 1129,803 1133,788 1133,764 1126,756 1114,753 1104,747 1095,739 1105,730 1116,720')
ln('g-n2','low-ground','1125,722 1130,728 1146,736 1163,736 1178,733')
ln('g-n2h','low-ground','1178,733 1186,729',W,'walls-hidden')
ln('g-n3','low-ground','1186,729 1198,720 1214,723 1232,723')
ln('hill','low-ground','1160,822 1158,808 1159,794 1166,781 1178,774')
ln('hill-e','low-ground','1186,774 1190,774 1199,778 1205,788 1206,800 1202,812 1194,824 1180,828 1166,827')
ln('cave-k','low-ground','1178,774 1180,799 1188,799 1190,774',T)
ln('g-s','low-ground','1045,1015 1044,1024 1041,1031 1032,1043 1035,1053 1030,1064 1031,1077 1040,1083 1060,1083 1080,1080 1095,1078 1110,1082 1140,1083 1170,1085 1192,1085 1205,1082 1211,1074 1212,1060')
ln('g-sh','low-ground','1212,1060 1212,1052',W,'walls-hidden')
ln('g-s2','low-ground','1212,1052 1210,1041 1200,1036 1189,1029 1170,1030 1152,1031 1144,1034')
ln('g-tongue','low-ground','1116,1028 1121,1037',W,'walls-hidden')
ln('cave-iw','low-ground','1121,1037 1122,1054',T)
ln('cave-ie','low-ground','1132,1037 1131,1056',T)
# shores: near bank
ln('sh-b','west-camp','744,988 762,987 780,987 790,984 800,982 812,986 832,989 845,990')
ln('sh-b2','west-camp','854,990 868,989 884,986')
ln('sh-n','low-ground','884,986 896,989 912,988 922,987 938,990 950,986 972,989 983,992 993,1010 995,1030 1006,1052 1007,1072 1005,1091 1010,1106 1040,1108 1078,1109 1118,1108 1140,1110 1165,1110 1188,1111 1215,1112')
ln('sh-e','low-ground','1222,1112 1232,1110 1239,1100 1242,1094 1242,1060')
ln('sh-eh','low-ground','1242,1060 1244,1052',W,'walls-hidden')
ln('sh-e2','low-ground','1244,1052 1246,1046 1243,1036 1241,1012 1229,1000 1200,997 1185,986 1177,970 1177,954 1167,938 1165,926 1177,902 1177,887 1181,875 1191,864 1206,857 1223,857 1238,847 1249,844 1261,851 1274,857 1290,857 1301,850 1306,838 1305,822 1300,813 1290,807 1268,807 1255,800 1245,788 1241,776 1240,760 1231,746 1229,734 1232,723')
ln('rv-nw','river','1232,723 1239,710 1241,690 1246,672 1243,640 1240,622 1229,613 1200,612 1186,600 1179,578',E)
ln('rv-e','river','1190,578 1196,592 1208,602 1232,605 1249,620 1253,640 1256,668 1253,692 1247,712 1238,733 1246,750 1250,776 1257,789 1267,796 1290,799 1306,806 1315,819 1314,845 1304,858 1292,867 1278,866 1264,861 1250,852 1238,858 1222,866 1200,868 1190,879 1186,900 1173,924 1182,940 1187,956 1187,972 1195,983 1206,989 1224,990 1240,997 1251,1010 1251,1030 1254,1044 1253,1052',E)
ln('rv-eh','river','1253,1052 1252,1060',E,'walls-hidden')
ln('rv-e2','river','1252,1060 1250,1085 1240,1107 1238,1118 1248,1135 1250,1163 1262,1180 1290,1184 1312,1194 1323,1186 1336,1180 1372,1178 1390,1182 1408,1183',E)
ln('rv-se','river','1320,1203 1336,1190 1352,1186 1384,1188 1408,1190',E)
ln('rv-s','river','886,1004 908,1001 930,1000 954,1001 972,1004 982,1014 984,1032 987,1052 984,1070 989,1087 996,1102 1008,1120 1036,1124 1056,1120 1075,1122 1095,1124 1115,1120 1135,1121 1162,1123',E)
ln('rv-wn','river','557,986 590,987 620,987 650,986 690,985 724,984',E)
ln('rv-ws','river','557,999 600,1000 640,1000 680,999 712,1001 722,1009 729,1012',E)
ln('rv-ws2','river','744,1012 756,1008 764,1000 782,1000 795,992 812,993 847,994',E)
# causeway, planks and bridges
ln('cw-w','causeway','724,984 730,988 730,1006 729,1012')
ln('cw-e','causeway','744,988 743,1000 744,1012')
ln('pk1w','plank-bridges','843,987 853,1004',B); ln('pk1e','plank-bridges','850,983 860,1000',B)
ln('pk2w','plank-bridges','1215,1108 1215,1129',B); ln('pk2e','plank-bridges','1222,1108 1222,1129',B)
ln('hbn-w','hanging-bridges','1178,719 1178,774',B); ln('hbn-e','hanging-bridges','1186,719 1186,774',B)
ln('hbs-w','hanging-bridges','1160,822 1114,882',B); ln('hbs-e','hanging-bridges','1166,827 1121,887',B)
ln('fb-n','fort-way','1206,1052 1266,1052',B); ln('fb-s','fort-way','1206,1060 1266,1060',B)
ln('fw-n','fort-way','1069,1031 1069,1047 1076,1054 1086,1057 1121,1054 1140,1057 1168,1058 1190,1055 1206,1052',T)
ln('fw-s','fort-way','1058,1032 1058,1043 1063,1054 1072,1062 1085,1068 1096,1068 1120,1063 1140,1067 1172,1068 1190,1065 1206,1060',T)
ln('fe-n','fort-way','1266,1052 1292,1051 1296,1050',T); ln('fe-s','fort-way','1266,1060 1283,1062 1296,1059',T)
# ---- south-west camp
ln('c-west','south-camp','729,1012 727,1028 731,1047 724,1066 727,1090 732,1106 742,1115 754,1119 764,1130 778,1133 787,1144 793,1160 801,1180 797,1194 788,1210 791,1222 785,1232')
ln('c-bowl','south-bowl','785,1232 768,1239 747,1252 730,1270 726,1283 731,1300 729,1314 742,1317 758,1321 776,1321 792,1312 804,1296 808,1283 816,1264',W,**{'data-unreached':'1'})
ln('c-pal','south-camp','785,1232 798,1237 806,1242 811,1250 816,1264',B)
ln('c-hut-n','south-camp','799,1221 803,1212 813,1208 823,1211 827,1215',B)
ln('c-hut-s','south-camp','828,1225 823,1234 813,1238 803,1234 799,1230',B)
ln('c-mound','south-camp','799,1174 807,1178 813,1186 818,1194 814,1200 804,1204 789,1208')
ln('c-s','south-camp','816,1264 824,1259 842,1259 854,1272 855,1287 868,1298 876,1314 887,1321 903,1325 918,1337 920,1354 928,1370 946,1376 955,1384 966,1383 978,1387 988,1382')
ln('f-s','south-woods','988,1382 1005,1389 1022,1393 1034,1388 1044,1378 1063,1379')
ln('f-c1','south-woods','1063,1379 1057,1406 1063,1409 1076,1388',T)
ln('f-s2','south-woods','1076,1388 1088,1383 1101,1389')
ln('f-c2','south-woods','1101,1389 1113,1410 1119,1407 1112,1377',T)
ln('y-in','yughott-way','1112,1377 1133,1378 1146,1386 1162,1386 1171,1396 1175,1408 1174,1421 1160,1430 1144,1431 1128,1435 1110,1435')
ln('y-out','yughott-way','1110,1445 1118,1451 1145,1452 1165,1448 1177,1440 1184,1422 1194,1413 1192,1398 1183,1384 1165,1377 1157,1367 1146,1366 1136,1359 1129,1338 1119,1318')
ln('y-tn','yughott-way','1110,1435 1092,1436 1075,1437',T); ln('y-ts','yughott-way','1110,1445 1092,1445 1075,1446',T)
ln('f-e','south-woods','1119,1318 1107,1312 1103,1302 1113,1291 1131,1287 1130,1279 1137,1265 1146,1257 1161,1257')
ln('r-w','ronfaure-way','1161,1257 1168,1264 1175,1288 1186,1305 1203,1311 1212,1322 1229,1323 1236,1336 1237,1351 1242,1367 1243,1392 1244,1417')
ln('r-e','ronfaure-way','1253,1417 1252,1386 1259,1378 1257,1336 1249,1319 1229,1313 1200,1300 1194,1288 1190,1265 1184,1255 1165,1249 1157,1239 1145,1239')
ln('f-n','south-woods','1145,1239 1133,1226 1129,1205 1118,1194 1094,1179 1076,1172')
ln('f-c3','south-woods','1076,1172 1062,1150 1057,1152 1063,1183',T)
ln('f-n2','south-woods','1063,1183 1044,1182 1030,1168 1014,1168 1004,1173 987,1182 974,1175')
ln('c-e','south-camp','974,1175 952,1174 940,1160 938,1142')
ln('c-c2','south-camp','938,1142 961,1128 958,1121 930,1127',T)
ln('c-e2','south-camp','930,1127 930,1112 937,1099 938,1086 930,1071 918,1062 912,1053 890,1048 876,1041 870,1028 873,1013 886,1004')
ln('c-in','south-camp','744,1012 748,1020 741,1032 748,1042 747,1056 740,1064 741,1077 746,1088 750,1103 757,1107 770,1111 781,1113 787,1119 807,1118')
ln('c-c1','south-camp','807,1118 801,1089 806,1086 820,1108',T)
ln('c-in2','south-camp','820,1108 832,1113 856,1113 876,1116 899,1109 913,1102 918,1092 916,1074 906,1065 886,1061 870,1053 861,1040 858,1022 853,1004')
ln('sh-s2','south-camp','858,997 868,999 886,1004')
ln('f-in','south-woods','939,1292 937,1278 929,1254 917,1247 910,1238 921,1227 938,1219 937,1214 942,1204 954,1191 967,1190 986,1195 1004,1192 1030,1193 1040,1200 1046,1214 1044,1228 1032,1238 1014,1239 1000,1246 991,1260 986,1280 993,1302 1001,1315 1014,1321 1033,1322 1045,1335 1046,1348 1038,1361 1028,1367 1004,1368 978,1364 966,1368 950,1367 943,1356 937,1345 936,1332 929,1322 929,1307')
ln('f-c4','south-woods','929,1307 958,1311 962,1306 939,1292',T)
# ---- south-east camp
ln('e-w','east-camp','1162,1123 1168,1132 1175,1152 1184,1166 1195,1186 1210,1194 1226,1194 1236,1207 1239,1226 1252,1240 1265,1246 1275,1258 1290,1258 1301,1248 1311,1230 1319,1216 1320,1203')
ln('e-sh','east-camp','1162,1123 1180,1121 1198,1124 1215,1125')
ln('e-sh2','east-camp','1222,1126 1230,1129 1240,1142 1242,1166 1255,1185 1287,1192 1309,1203 1320,1203')
# ---- floors: seeds in faces of the lines named, with closing segments
def P(n):
    for l in L:
        if l[0]==n: return l[4]+([l[4][0]] if l[5] else [])
    raise KeyError(n)
F=[]
FI='rm-f-floor_field';FB='rm-f-floor_built';PA='rm-f-paper'
def fl(area,layer,cls,names,closes,seeds,holes=(),**ex):
    lines=[LineString(P(n)) for n in names.split()]+[LineString(pts(c)) for c in closes]
    faces=list(polygonize(unary_union(lines)))
    out=[]
    for s in pts(seeds):
        f=[f for f in faces if f.contains(Point(s))]
        if not f: print('NO FACE',area,layer,s,'free ends',free(lines)); continue
        out+=f
    if not out:return
    g=unary_union(out)
    for h in holes:g=g.difference(Polygon(pts(h)))
    for q in (g.geoms if hasattr(g,'geoms') else [g]): F.append((area,layer,cls,q,ex))
def free(lines):
    c=collections.Counter()
    for l in lines:
        for p in(l.coords[0],l.coords[-1]):c[p]+=1
    return [tuple(map(int,p)) for p,n in c.items() if n==1]
def poly(area,layer,cls,s,**ex):F.append((area,layer,cls,Polygon(pts(s)),ex))
POND1='800,673 804,670 812,670 818,675 818,685 812,690 803,688 800,682'
POND2='734,1298 740,1294 749,1295 754,1301 752,1309 745,1312 736,1309'
fl('north-camp','floor-L0',FI,'a-west a-path-n a-east a-spur',['920,838 935,841','973,658 983,667','1095,665 1095,682','1009,797 999,787','939,777 930,793','930,793 929,812 937,823 935,841'],'900,770',[POND1])
fl('west-camp','floor-L0',FI,'b-west b-east b-east2 sh-b sh-b2 pl-s sh-n',['920,838 935,841','931,929 931,941','744,988 724,984','845,990 854,990','1027,989 995,1030'],'800,920')
fl('low-ground','floor-L0',FI,'pl-s g-s g-s2 g-w g-nw g-nwh g-n g-n2 g-n2h g-n3 g-sh sh-n sh-e sh-eh sh-e2 pl-e g-tongue',['1027,989 995,1030','1045,1015 1036,1005','1132,1037 1121,1037','1113,858 1115,870','1116,720 1125,722','1215,1112 1222,1112'],'1150,900 1020,1050 1126,1033')
fl('south-camp','floor-L0',FI,'c-west c-s c-e c-e2 c-in c-in2 sh-s2 c-pal f-in',['729,1012 744,1012','807,1118 820,1108','853,1004 858,997','938,1142 930,1127','974,1175 967,1190','988,1382 978,1364','929,1307 939,1292'],'860,1160')
fl('south-bowl','floor-L0',FI,'c-bowl c-pal',[],'770,1280',[POND2])
fl('south-woods','floor-L0',FI,'f-s f-s2 f-e f-n f-n2 f-in',['974,1175 967,1190','988,1382 978,1364','1063,1379 1076,1388','1101,1389 1112,1377','1112,1377 1119,1318','1161,1257 1145,1239','1063,1183 1076,1172'],'1070,1280')
fl('yughott-way','floor-L0',FI,'y-in y-out',['1112,1377 1119,1318','1110,1435 1110,1445'],'1185,1405')
fl('ronfaure-way','floor-L0',FI,'r-w r-e',['1161,1257 1145,1239','1244,1417 1253,1417'],'1200,1306')
fl('east-camp','floor-L0',FI,'e-w e-sh e-sh2',['1215,1125 1222,1126'],'1250,1210')
fl('north-tunnel','floor-L0',FI,'nt-room',['1126,634 1142,624'],'1120,610')
fl('north-tunnel','floor-L0',PA,'nt-w nt-e',['1126,634 1142,624','1116,720 1125,722'],'1120,700')
fl('plateau-tunnels','floor-L0',PA,'t-s t-n t-ne t-in',['931,929 931,941','999,787 1009,797','1113,858 1115,870'],'1050,870')
fl('yughott-way','floor-L0',PA,'y-tn y-ts',['1110,1435 1110,1445','1075,1437 1075,1446'],'1090,1440')
for n,a in [('a-cave','north-camp'),('a-cave2','north-camp'),('cave-h','low-ground'),('cave-k','low-ground'),('f-c1','south-woods'),('f-c2','south-woods'),('f-c3','south-woods'),('c-c2','south-camp'),('c-c1','south-camp'),('f-c4','south-woods')]:
    F.append((a,'floor-L0',PA,Polygon(P(n)),{}))
poly('low-ground','floor-L0',PA,'1121,1037 1122,1054 1123,1064 1130,1064 1131,1056 1132,1037')
# upper level
fl('plateau','floor-L1',FI,'pl-s pl-sw pl-w pl-e',['1058,1032 1069,1031','1114,882 1121,887'],'1000,950')
fl('upper-path','floor-L1',FI,'p-n p-s',['1095,665 1095,682','1178,719 1186,719'],'1150,670')
fl('low-ground','floor-L1',FI,'hill hill-e',['1178,774 1186,774','1160,822 1166,827'],'1185,800')
fl('fort-way','floor-L1',PA,'fw-n fw-s',['1058,1032 1069,1031','1206,1052 1206,1060'],'1100,1060')
poly('fort-way','floor-L1',FB,'1206,1052 1266,1052 1266,1060 1206,1060')
fl('fort-way','floor-L1',PA,'fe-n fe-s',['1266,1052 1266,1060','1296,1050 1296,1059'],'1280,1056')
fl('causeway','floor-L1',FI,'cw-w cw-e',['724,984 744,988','729,1012 744,1012'],'737,1000')
poly('plank-bridges','floor-L1',FB,'843,987 850,983 860,1000 853,1004')
poly('plank-bridges','floor-L1',FB,'1215,1108 1222,1108 1222,1129 1215,1129')
poly('hanging-bridges','floor-L1',FB,'1178,719 1186,719 1186,774 1178,774')
poly('hanging-bridges','floor-L1',FB,'1160,822 1166,827 1121,887 1114,882')
# past the exits
poly('ronfaure-way','context',FI,'1244,1417 1253,1417 1255,1427 1262,1444 1270,1457 1271,1470 1268,1490 1254,1516 1252,1536 1244,1536 1246,1522 1251,1502 1260,1487 1262,1469 1258,1455 1249,1439')
poly('yughott-way','context',PA,'1075,1437 1055,1442 1040,1452 1024,1455 1008,1452 992,1442 974,1437 960,1436 960,1444 976,1446 1006,1461 1024,1464 1040,1462 1058,1451 1075,1446',**{'data-covered':'yes'})
poly('fort-way','context',PA,'1296,1050 1308,1045 1323,1035 1337,1032 1356,1035 1373,1045 1388,1051 1411,1052 1411,1062 1397,1061 1373,1054 1354,1043 1336,1042 1325,1044 1308,1054 1296,1059',**{'data-covered':'yes'})
UP=unary_union([q for a,l,c,q,ex in F if l=='floor-L1' and a in('plateau','upper-path','low-ground')])
NL=[]
for l in L:
    if l[3]!='walls' or l[2]!=T or l[1]=='fort-way': NL.append(l);continue
    g=LineString(l[4]+([l[4][0]] if l[5] else []))
    def runs(x):
        gs=[z for z in getattr(x,'geoms',[x]) if z.geom_type=='LineString' and z.length>=2]
        if len(gs)>1:
            from shapely.ops import linemerge
            m=linemerge(gs);gs=list(getattr(m,'geoms',[m]))
        return [[(round(a),round(b)) for a,b in z.coords] for z in gs]
    ins,outs=runs(g.intersection(UP)),runs(g.difference(UP))
    if not ins: NL.append(l);continue
    for k,q in enumerate(outs+ins):
        nm=l[0] if k==0 else f'{l[0]}~{k}'
        NL.append((nm,l[1],l[2],'walls' if k<len(outs) else 'walls-hidden',q,False,l[6]))
L=NL
NAMES=[('west-camp','West Camp'),('north-camp','North Camp'),('upper-path','Upper Path'),('low-ground','Low Ground'),('plateau-tunnels','Plateau Tunnels'),('north-tunnel','North Tunnel'),('river','River'),('south-bowl','South Bowl'),('south-camp','South Camp'),('south-woods','South Woods'),('east-camp','East Camp'),('yughott-way','Way to Yughott Grotto'),('ronfaure-way','Way to West Ronfaure'),('plateau','Plateau'),('fort-way','Way to Fort Ghelsba'),('causeway','Causeway'),('plank-bridges','Plank Bridges'),('hanging-bridges','Hanging Bridges')]
# traced ids: the traced line that runs along most of a line
TR=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    TR.append((m[1],LineString([tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])])))
used=collections.Counter();n=0
def tid(p):
    global n
    g=LineString(p)
    best=max(((t.buffer(6).intersection(g).length/g.length,i) for i,t in TR))
    if best[0]>.55:
        used[best[1]]+=1
        return best[1]+('' if used[best[1]]==1 else f'.{used[best[1]]}')
    n+=1;return f'wall-{n}'
def d(q):
    r=lambda c:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(c)[:-1])+' Z'
    return ' '.join(r(c.coords) for c in[q.exterior,*q.interiors])
if __name__=='__main__':
    src=open('drawing.svg').read();head=src[:src.index('</style></defs>')]+'</style></defs>\n'
    order=['context','floor-L0','floor-L1','walls-hidden','walls']
    out=collections.defaultdict(list);k=0
    for a,l,c,q,ex in F:
        k+=1;e=''.join(f' {x}="{y}"' for x,y in ex.items())
        rule=' fill-rule="evenodd"' if q.interiors else ''
        out[a].append((order.index(l),f'<path id="floor-{k}" class="{c}" data-layer="{l}"{e}{rule} d="{d(q)}"/>'))
    M={};import json;OLD=json.load(open('scratch/names.r0.json'));n=max(int(v[5:]) for v in OLD.values() if v[5:].isdigit())
    for v in OLD.values():
        if v.startswith('wall-t'):used[v.split('.')[0]]+=1
    for name,a,c,l,p,cl,ex in L:
        i=OLD.get(name) or tid(p);M[name]=i;e=''.join(f' {x}="{y}"' for x,y in ex.items())
        out[a].append((order.index(l),f'<path id="{i}" class="{c}" data-layer="{l}"{e} d="M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if cl else '')+'"/>'))
    s=head
    for i,nm in NAMES:
        s+=f'<g id="{i}" data-name="{nm}">\n'+'\n'.join(x for _,x in sorted(out[i],key=lambda t:t[0]))+'\n</g>\n'
    open('out/drawing.svg','w').write(s+'</svg>\n')
    import json;json.dump(M,open('scratch/names.json','w'),indent=1)
    print(len(L),'lines',len(F),'floors')
