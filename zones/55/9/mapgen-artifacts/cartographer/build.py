import re
from shapely.geometry import Polygon,LineString,MultiLineString,Point
from shapely.ops import linemerge,unary_union
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
R={}
R['north-shore']=P("""998,978 1009,969 1011,954 1018,945 1017,936 1011,920 1005,917 1005,910 1012,892 1014,886 1009,880 1003,861 986,854 972,848 947,844 947,826 954,817 947,795 940,787 947,768 954,754 948,729 940,722 946,710 946,698 944,691 951,686 954,679 960,676 968,676 972,682 975,690 973,710 966,718 973,744 979,750 973,765 974,783 981,803 1012,816 1038,820 1036,836 1030,848 1037,872 1044,877 1038,892 1038,911 1044,931 1060,939 1094,947 1102,954 1112,953 1131,941 1152,946 1176,941 1178,951 1177,972 1167,981 1165,992 1173,1001 1181,1005 1190,1005 1197,999 1217,999
1217,986 1197,986 1190,992 1179,991 1178,986 1189,977 1191,958 1198,940 1198,924 1203,890 1210,880 1207,870 1203,858 1197,852 1202,832 1197,813 1197,808 1248,807 1263,812 1285,806 1303,798 1320,774 1319,763 1315,752 1316,745 1344,743
1344,729 1312,729 1296,723 1279,729 1268,729 1258,743 1244,754 1240,771 1245,787 1236,792 1217,792 1195,786 1145,782 1139,778 1139,756 1153,754 1162,758 1169,752 1187,748 1195,734 1203,710 1203,696 1220,689 1224,681 1229,677 1234,671 1242,667 1248,661 1250,657
1244,657 1239,649 1232,649 1222,659 1214,662 1200,650 1194,646 1178,659 1169,674 1160,682 1157,692 1174,701 1172,709 1161,716 1154,726 1149,724 1130,710 1116,722 1108,733 1106,747 1093,749 1091,754 1110,766 1108,772 1094,790 1110,808 1125,814 1133,827 1140,825 1152,810 1156,813 1160,822 1174,830 1158,845 1155,852 1155,872 1174,898 1162,904 1155,917 1150,918 1145,907 1132,899 1119,899 1108,901 1090,917 1085,918 1076,906 1066,897 1081,884 1085,870 1086,860 1083,852 1067,832 1067,827 1082,813 1083,808 1070,796 1058,788 1047,786 1041,770 1034,778 1027,790 1022,789 1014,777 1022,774 1030,769 1034,763 1041,756 1028,750
1023,749 1021,745 1021,730 1017,720 1005,709 1002,702 1018,683 1017,678 1013,676 1006,668 994,660 981,656 975,660 966,662 955,664 949,659 943,647
937,648 922,659 916,669 913,682 902,684 899,688 902,692 917,702 916,707 902,717 899,724 899,744 901,749 916,764 917,770 901,782 899,792 898,812 893,816 893,821 892,827
898,834 906,831 917,833 914,841 902,853 907,859 914,869 927,877 940,878 940,886 944,894 952,885 958,874 964,877 982,895 970,904 963,917 963,930 965,941 980,957 984,972""")
R['west-islet']=P("760,1064 745,1047 729,1043 725,1034 709,1026 697,1026 680,1039 661,1048 647,1063 645,1068 661,1086 660,1093 648,1107 647,1120 650,1133 647,1141 657,1146 675,1145 700,1150 709,1149 725,1143 728,1135 741,1131 748,1116 748,1103 746,1085 760,1070")
R['west-islet:hole']=P("693,1050 703,1047 712,1049 717,1057 716,1068 714,1077 719,1090 719,1102 710,1109 699,1108 692,1099 690,1085 689,1066")
R['small-islet']=P("775,1059 783,1053 775,1042 775,1030 792,1026 805,1031 809,1024 819,1024 826,1031 826,1060 821,1070 803,1067 791,1083 776,1080 774,1069")
R['middle-islet']=P("803,1006 813,1007 835,1002 853,1018 872,1002 877,985 891,981 894,972 893,950 881,938 873,918 863,909 853,901 842,911 837,913 836,905 828,904 822,901 817,904 809,901 797,900 788,905 777,903 773,911 777,925 774,939 770,955 772,969 784,985 791,1000")
R['middle-islet:hole']=P("813,957 816,949 828,946 845,944 862,944 871,947 876,957 872,966 862,972 850,969 838,973 824,975 815,970")
R['round-islet']=P("903,976 911,969 921,968 940,975 949,984 950,992 944,998 943,1006 936,1011 934,1018 925,1019 912,1005 910,996 902,987")
R['south-shore']=P("926,1035 934,1030 941,1032 957,1044 962,1046 970,1036 980,1029 984,1008 990,999 996,1005 1009,1007 1010,1034 997,1062 995,1068 974,1074 950,1076 947,1083 940,1107 948,1113 954,1139 947,1152 942,1170 946,1177 970,1178 970,1190 940,1198 898,1202 874,1197 850,1210 838,1203 821,1199 814,1190 818,1187 820,1176 835,1172 851,1158 861,1155 875,1155 887,1162 897,1174 904,1162 917,1156 917,1151 901,1133 899,1108 906,1097 917,1090 916,1085 899,1074 900,1070 913,1067 916,1052")
R['south-west-shore']=P("731,1157 731,1163 724,1182 721,1194 709,1197 707,1201 726,1213 722,1221 712,1226 706,1238 682,1222 663,1239 657,1258 646,1261 644,1265 649,1271 662,1277 664,1292 679,1298 688,1288 691,1267 720,1265 753,1261 762,1254 786,1255 794,1248 805,1249 800,1261 795,1263 794,1286 807,1286 807,1269 818,1257 819,1248 811,1239 795,1236 786,1240 756,1241 749,1239 754,1221 754,1204 785,1201 787,1187 794,1182 784,1176 764,1172 751,1161 736,1153")
R['south-ledge']=P("672,1320 675,1325 689,1327 690,1344 662,1344 664,1328")
R['east-islet']=P("1089,675 1093,680 1095,687 1095,698 1105,698 1110,694 1122,701 1130,702 1141,699 1148,692 1146,682 1138,676 1145,668 1145,655 1136,645 1125,652 1112,656 1103,656 1096,660 1087,668")
R['centre-islet']=P("1097,859 1095,842 1113,840 1123,834 1132,836 1133,845 1142,862 1136,872 1135,879 1116,888 1110,883 1102,869 1098,866")
R['north-east-strip']=P("1264,676 1270,682 1275,690 1272,700 1260,699 1258,704 1230,704 1244,694 1252,691 1260,684")
W={}
W['wreck-east']=P("1028,750 1041,756 1046,758 1053,754 1058,748 1089,682 1089,675 1087,668 1084,665 1077,661 1067,661 1060,667 1055,677 1042,706 1034,722 1028,735 1027,742")
W['wreck-west']=P("892,827 898,834 903,839 901,845 896,852 850,896 842,902 836,905 828,904 822,901 818,894 817,886 820,879 830,869 862,839 872,830 877,826 884,824 889,823")
B={'bridge-west-south':("725,1137 729,1148 737,1159",7),'bridge-west':("752,1067 768,1065 783,1065",7),
'bridge-small-islet':("806,999 808,1012 815,1027",7),'bridge-middle-islet':("887,976 898,982 912,984",7),
'bridge-round-islet':("927,1010 931,1023 930,1039",7),'bridge-centre-west':("1076,866 1090,862 1106,862",7),
'bridge-centre-north':("1134,811 1128,828 1127,842",7),'bridge-east-islet':("1137,690 1151,687 1166,689",7)}
OPEN=[P(s) for s in ("1217,999 1217,986","1344,743 1344,729","970,1178 970,1190","794,1286 807,1286","690,1344 662,1344","1258,704 1230,704",
 "1028,750 1041,756","892,827 898,834","1089,675 1087,668","836,905 828,904")]
COAST=[('north-shore',"998,978 993,984 989,992 990,999"),('south-west-shore',"794,1182 801,1181 808,1186 814,1190"),('south-west-shore',"679,1298 675,1305 670,1312 672,1320"),
('north-stack',"981,656 984,647 981,636 976,631 963,628 949,632 944,637 943,647"),('north-east-strip',"1250,657 1254,653 1254,646 1261,644 1270,651 1267,663 1264,676")]
LEDGE=[('north-shore',"1023,749 1017,750 1014,762"),('north-shore',"1003,764 1003,774 1014,777"),('north-shore',"898,812 905,811 913,815"),('north-shore',"906,831 917,829 924,824"),
('middle-islet',"817,904 818,916 823,922"),('middle-islet',"837,913 838,920 836,926"),('east-islet',"1117,655 1122,661 1121,674"),('east-islet',"1093,680 1103,681")]
DECK=[('wreck-east',"1038,714 1043,713 1051,717"),('wreck-west',"856,845 860,849 866,856")]
CTX=[('north-shore','field',"1217,986 1217,999 1252,999 1252,986"),('north-shore','field',"1344,729 1344,743 1378,743 1378,729"),('south-shore','field',"970,1178 970,1190 1003,1190 1003,1178"),
('south-west-shore','field',"794,1286 807,1286 807,1319 794,1319"),('south-ledge','field',"662,1344 690,1344 690,1354 684,1359 670,1359 664,1352")]
tr={}
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*?data-trace="([^"]*)"[^>]*? d="([^"]*)"',open('walls.svg').read()):
    if 'island' in m[0]: tr[m[1]]=LineString([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[3])])
areas=[k for k in R if ':' not in k]+list(W)+['north-stack','bridges']
out={a:[] for a in areas}
nf=0
def d(cs,close=False):
    q=[]
    for x,y in cs:
        p=(round(x),round(y))
        if not q or q[-1]!=p:q.append(p)
    if q[0]==q[-1] and len(q)>2: close=True;q.pop()
    return 'M'+' L'.join('%d,%d'%p for p in q)+(' Z' if close else '')
def floor(area,rings,layer,cls,extra=''):
    global nf;nf+=1
    out[area].append('<path id="floor-%d" class="rm-f-floor_%s" data-layer="%s"%s fill-rule="evenodd" d="%s"/>'%(nf,cls,layer,extra,' '.join(d(r,True) for r in rings)))
cand=[]
bridges={k:LineString(P(c)).buffer(w/2,cap_style=2,join_style=2) for k,(c,w) in B.items()}
allb=unary_union(list(bridges.values())); opens=unary_union([LineString(o).buffer(.6,cap_style=2) for o in OPEN])
polys={}
for k,r in R.items():
    p=Polygon(r); assert p.is_valid,k
    if ':' in k: continue
    polys[k]=Polygon(r,[R[k+':hole']] if k+':hole' in R else [])
    un=' data-unreached="1"' if k in('south-ledge','north-east-strip') else ''
    floor(k,[r]+([R[k+':hole']] if k+':hole' in R else []),'floor-L0','field')
land=unary_union(list(polys.values()))
hulls={k:Polygon(r) for k,r in W.items()}
for k in W: assert hulls[k].is_valid; floor(k,[W[k]],'floor-L0','built')
def lines(g):
    if g.is_empty:return []
    if g.geom_type=='LineString':return [g]
    m=linemerge(g) if len(g.geoms)>1 else g.geoms[0]
    return [m] if m.geom_type=='LineString' else list(m.geoms)
lines2=lambda g:list(g.geoms) if hasattr(g,"geoms") else [g]
hb=unary_union([LineString(W[k]+W[k][:1]) for k in W])
for k,r in R.items():
    a=k.split(':')[0]; ln=LineString(r+r[:1])
    un=' data-unreached="1"' if k in('south-ledge','north-east-strip') else ''
    for l in lines(ln.difference(allb).difference(opens).difference(hb)): 
        if l.length>1.5:cand.append((a,l,'rm-s-wall','walls',un))
    for l in lines(ln.intersection(allb)):
        if l.length>1.5:cand.append((a,l,'rm-s-wall','walls-hidden',''))
for k in W:
    for l in lines(LineString(W[k]+W[k][:1]).difference(opens)):
        if l.length>1.5:cand.append((k,l,'rm-s-wall_built','walls',''))
for k,b in bridges.items():
    floor('bridges',[list(min(lines2(b.difference(land.buffer(-2.5))),key=lambda p:p.distance(LineString(P(B[k][0])).interpolate(.5,normalized=True))).exterior.coords)[:-1]],'floor-L1','built')
    c=LineString(P(B[k][0]))
    for s in (B[k][1]/2,-B[k][1]/2):
        for l in lines(c.offset_curve(s,join_style=2).difference(land)):
            if l.length>2:cand.append(('bridges',l,'rm-s-wall_built','walls',''))
for a,s in COAST:cand.append((a,LineString(P(s)),'rm-s-wall','walls',' data-unreached="1"' if a=='north-east-strip' else ''))
for a,s in DECK:cand.append((a,LineString(P(s)),'rm-s-wall_built','walls',''))
for a,s in LEDGE:cand.append((a,LineString(P(s)),'rm-s-wall','walls','LEDGE'))
for a,c,s in CTX:floor(a,[P(s)],'context',c,' data-covered="yes"' if a=='north-shore' else '')
used={};n=0;ids={}
for i in sorted(range(len(cand)),key=lambda i:-cand[i][1].length):
    a,l,c,la,x=cand[i]
    best=max(((l.intersection(t.buffer(2.5)).length,t.length,k) for k,t in tr.items() if k not in used and k not in ("wall-t67b37","wall-ta584c","wall-t1f545")),default=(0,0,''))
    if best[0]>.5*best[1] and best[0]>4: used[best[2]]=1;ids[i]=best[2]
for i,(a,l,c,la,x) in enumerate(cand):
    if i not in ids:n+=1;ids[i]='wall-%d'%n
    id=ids[i]
    if x=='LEDGE':id=id.replace('wall','ledge');x=''
    out[a].append('<path id="%s" class="%s" data-layer="%s"%s d="%s"/>'%(id,c,la,x,d(l.coords)))
s=open('out/drawing.svg').read(); head=s[:s.index('</style></defs>')+15]
s=head+'\n'+''.join('<g id="%s" data-name="%s">\n%s\n</g>\n'%(a,a.replace('-',' ').title(),'\n'.join(out[a])) for a in areas)+'</svg>\n'
open('out/drawing.svg','w').write(s); print({a:len(v) for a,v in out.items()})
