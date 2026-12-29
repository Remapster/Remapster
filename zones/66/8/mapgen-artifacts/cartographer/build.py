import re
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def T(f,pts): return [f(*p) for p in pts]
rev=lambda l:l[::-1]
E_=lambda x,y:(2048-x,y)            # west hall -> east hall
S_=lambda x,y:(2048-y,2048-x)       # west hall -> south hall
# --- west hall rim
Wn=P("890,941 889,947 885,950 876,949 870,952 855,952 850,948 841,947 835,944 826,944 822,950 822,978 824,984 824,996 818,1003 812,1010 808,1019 808,1029 811,1037 820,1044 824,1052 824,1061 819,1070 819,1078 815,1086 816,1094 819,1097 825,1100 827,1110")
Ws=P("838,1110 838,1102 841,1098 850,1098 856,1096 871,1096 877,1099 888,1099 890,1107")
We1=P("901,941 902,947 909,951 912,957 911,966 908,977 905,982 904,996 906,1002 905,1010 904,1018")
We2=P("904,1030 905,1038 907,1043 904,1051 904,1061 908,1070 909,1079 912,1083 912,1091 909,1097 904,1099 902,1107")
# --- west hall ledges
L_up=P("850,1026 847,1019 845,1013 842,1004 833,996 832,985 830,981")
L_lo=P("836,1014 840,1024 840,1033 832,1045 831,1062 828,1069")
# more ledges of the west hall: corners and terraces, cut at the log bridges
C_nw=P("844,956 843,962 836,967 830,973"); C_ne=P("882,958 886,963 891,971 900,972")
C_se=P("900,1076 891,1077 886,1083 882,1090"); C_sw=P("846,1090 842,1084 837,1077 828,1076")
T_n=P("851,956 855,960 873,960 875,958"); T_s=P("875,1090 870,1087 858,1087 853,1090")
T_e1=P("900,979 896,986 897,1001 898,1008 901,1014 904,1018"); T_e2=P("904,1030 901,1034 899,1043 896,1053 896,1064 900,1069")
def H(x0,x1,yi,yo,g): return [(x0,min(yi,yo)),(x1,min(yi,yo)),(x1,max(yi,yo)),(x0,max(yi,yo))],[[(q,yi),(q,yo)] for q in g]
def V(y0,y1,xi,xo,g): return [(xi,y0),(xo,y0),(xo,y1),(xi,y1)],[[(xi,q),(xo,q)] for q in g]
LOG=dict(nw_t=H(841,854,956,951,(844,851)),nw_l=V(972,985,830,825,(973,981)),ne_t=H(871,884,958,953,(882,875)),ne_r=V(969,982,900,905,(972,979)),
 se_r=V(1066,1079,900,905,(1076,1069)),se_b=H(871,884,1090,1095,(882,875)),sw_l=V(1066,1079,828,823,(1076,1069)),sw_b=H(844,857,1090,1095,(846,853)))
TL=lambda f,L:(T(f,L[0]),[T(f,x) for x in L[1]])
S1=P("832,985 836,979 847,979 851,976 851,965 855,960")
S2=P("873,960 877,964 877,975 880,978 893,979 896,986")
S3=P("896,1064 893,1069 880,1070 877,1073 877,1083 870,1087")
S4=P("858,1087 851,1083 850,1072 847,1069 835,1068 831,1062")
# --- middle hall
Mnw=P("1018,952 1008,951 1002,949 997,952 987,952 980,948 969,947 963,944 954,944 950,950 950,977 952,984 952,995 949,1003 951,1010 952,1018")
Mne=P("1030,952 1040,951 1047,949 1052,952 1063,952 1068,949 1096,950 1103,952 1105,958 1101,969 1100,978 1096,985 1096,996 1099,1003 1097,1011 1096,1018")
Mse=P("1096,1030 1098,1038 1100,1045 1096,1053 1096,1063 1099,1069 1098,1097 1095,1104 1085,1104 1079,1101 1068,1101 1061,1096 1051,1096 1046,1099 1038,1097 1030,1096")
Msw=P("1018,1096 1010,1098 1002,1100 994,1096 985,1096 979,1099 947,1097 944,1093 945,1086 947,1078 947,1069 952,1060 952,1051 949,1045 951,1037 952,1030")
mC=P("972,956 971,965 965,971 958,974"); mL=P("958,981 960,986 959,1001 958,1008 955,1014 952,1018"); mT=P("1018,952 1014,955 1008,958 1001,959 986,960 979,956")
mLOG=[H(969,982,956,951,(972,979)),V(971,984,958,953,(974,981))]
tr=lambda x,y:(y,x)
st=P("960,986 964,979 976,979 979,976 979,964 986,960")
mx=lambda x,y:(2048-x,y); my=lambda x,y:(x,2048-y); mxy=lambda x,y:(2048-x,2048-y)
mound=P("1001,1003 1009,999 1016,999 1022,1003 1031,1004 1038,1010 1043,1016 1044,1026 1037,1038 1030,1044 1005,1045 1000,1041 1001,1030 1003,1022 999,1010")
mound2=P("1022,1003 1012,1005 1007,1010 1006,1017 1003,1022")
top=P("1018,1014 1021,1012 1027,1012 1033,1019 1033,1027 1026,1033 1015,1033 1012,1029 1017,1021")
# --- rims of the other halls
En,Es,Ee1,Ee2=[T(E_,l) for l in (Wn,Ws,We1,We2)]
Sn1=T(S_,We1); Sn2=T(S_,We2)       # north rim, right and left of the mouth
Se=T(S_,Wn[:22])                    # tunnel mouth NE, east side, south to the corner bay
Sw=T(S_,rev(Ws[3:]))+P("947,1206 945,1211 944,1222 947,1225 969,1226 978,1227")
# Sw: NW mouth -> down the west side -> south-west corner; joins the end of Se
# --- tunnels (each runs between the ends of the rims)
t=dict(
 # outer side
 stubSW_w=P("827,1110 826,1122"), stubSW_e=P("838,1122 838,1110"),
 sw_out=[Ws[-1]]+P("892,1131 888,1138 884,1140 882,1146 883,1167 893,1174 900,1171 909,1170 913,1161 918,1157")+[Sw[0]],
 sw_in=[We2[-1]]+P("901,1120 902,1134 906,1142 916,1149 922,1147 938,1147")+[Sn2[-1]],
 midS_w=[Msw[0]]+P("1021,1107 1019,1117")+[Sn2[0]],
 midS_e=[Mse[-1]]+P("1029,1107")+[Sn1[-1]],
 midW_n=[We1[-1]]+P("931,1019 941,1021")+[Mnw[-1]],
 midW_s=[We2[0]]+P("941,1029 947,1028")+[Msw[-1]],
 midE_n=[Mne[-1]]+P("1107,1019 1133,1019")+[Ee1[-1]],
 midE_s=[Mse[0]]+P("1108,1027 1117,1029")+[Ee2[0]],
 # south-east tunnel
 se_s=[Se[0]]+P("1126,1157 1133,1155 1148,1158 1151,1163 1147,1182 1147,1196 1142,1205 1135,1212 1138,1222 1135,1230 1137,1234 1144,1236 1147,1251 1145,1261 1149,1280 1152,1287 1158,1291 1171,1284 1184,1285"),
 se_e=P("1184,1275 1171,1274 1162,1277 1159,1275 1155,1261 1157,1254 1158,1232 1165,1225 1167,1218 1164,1207 1156,1201 1158,1191 1157,1180 1163,1165 1164,1158 1161,1150 1165,1139 1163,1129 1157,1121")+[Es[-1]],
 se_n=[Ee2[-1]]+P("1147,1122 1153,1139 1151,1146 1130,1144 1123,1147")+[Sn1[0]],
 # east chamber
 e_s=[Es[0]]+P("1212,1129 1205,1139 1205,1147 1212,1154 1216,1161 1225,1158 1260,1156 1268,1164 1273,1166 1298,1164 1302,1155 1299,1148 1298,1139 1287,1133 1285,1122"),
 e_n=P("1275,1122 1277,1133 1270,1143 1264,1146 1235,1148 1221,1146 1218,1142 1222,1126")+[En[-1]],
 # north-east
 ne_e=[En[0]]+P("1157,929 1157,909 1162,905 1171,905 1179,902 1186,902"),
 ne_ch=P("1186,890 1167,890 1162,883 1161,877 1157,871 1158,848 1161,842 1168,838 1173,831 1168,822 1167,816 1164,814 1149,810 1140,814 1138,821 1139,841 1144,846 1148,853 1146,871 1133,885 1121,891 1113,890 1101,895 1095,892 1092,880 1093,870 1092,855 1098,848 1100,841 1098,835 1092,830 1090,824 1085,823 1079,826 1055,827 1043,823 1033,822 1029,819 1029,797 1032,787 1029,771 1037,767 1054,773 1069,775 1088,771 1095,768 1099,762 1091,749 1093,736"),
 nw_o=P("1083,736 1082,749 1085,759 1071,765 1055,763 1047,757 1037,755 1026,759 1016,756 995,763 983,763 976,761 969,762 963,759 957,761 956,766 950,771 948,778 956,791 955,806 956,813 954,827 944,830 934,826 916,828 910,824 906,819 902,818 884,818 878,821 874,829 877,836 878,844 889,851 891,858 890,873 886,883 879,891 851,890 840,893 835,877 838,863"),
 nw_w=P("826,863 827,870 825,880 828,887 829,896 835,905 839,907 848,900 858,901 877,905 886,905 892,912 890,922")+[Wn[0]],
 n_ring=P("899,852 906,841 912,838 937,836 951,844 957,842 962,836 967,835 969,829 965,809 966,793 961,781 964,775 979,772 994,773 1008,769 1016,770 1021,787 1019,794 1020,813 1017,822 1006,829 1004,835 1008,848 1019,858 1019,882 1015,886 1005,887 994,891 984,892 981,896 984,900 1005,901 1010,904 1019,922")+[Mnw[0]],
 n_l=[We1[0]]+P("900,918 902,907 911,900 934,901 939,896 937,892 925,891 915,885 902,871 899,852"),
 ne_ring=[Mne[0]]+P("1030,921 1040,912 1044,899 1042,893 1031,886 1028,876 1029,858 1034,846 1038,839 1043,837 1055,838 1069,836 1084,839 1087,845 1082,857 1083,873 1081,880 1079,893 1081,899 1091,906 1101,907 1111,900 1133,899 1141,901 1145,906 1148,918")+[Ee1[0]],
)
def chain(*ls):
    o=[]
    for l in ls:
        if o: assert o[-1]==l[0],(o[-1],l[0])
        o+= l if not o else l[1:]
    return o
Rout=chain(Wn,t['stubSW_w'])+chain(t['stubSW_e'],Ws,t['sw_out'],Sw)
Rout+=rev(Se)
Rout+=t['se_s'][1:]
Rout+=chain(t['se_e'],rev(Es),t['e_s'])
Rout+=chain(t['e_n'],rev(En),t['ne_e'])
Rout+=t['ne_ch']+chain(t['nw_o'])+t['nw_w'][:-1]
H1=chain(t['midS_e'],rev(Sn1),rev(t['se_n']),rev(Ee2),rev(t['midE_s']),Mse)
H2=chain(t['ne_ring'],Ee1,rev(t['midE_n']),rev(Mne))
H3=chain(t['n_l'],t['n_ring'],Mnw,rev(t['midW_n']),rev(We1))
H4=chain(We2,t['sw_in'],rev(Sn2),rev(t['midS_w']),Msw,rev(t['midW_s']))
def dd(p,c=True):
    o=[]
    for q in p:
        if not o or o[-1]!=q:o.append(q)
    if c and o[0]==o[-1]:o.pop()
    return 'M'+' L'.join('%d,%d'%q for q in o)+(' Z' if c else '')
G=[]; n={'wall':0,'ledge':0}
def g(i,name,els): G.append(f'<g id="{i}" data-name="{name}">\n'+'\n'.join(els)+'\n</g>')
def w(p,c=False,k='wall'):
    n[k]+=1; return f'<path id="{k}-{n[k]}" class="rm-s-wall" data-layer="walls" d="{dd(p,c)}"/>'
l=lambda p,c=False:w(p,c,'ledge')
ctx=lambda i,s:f'<path id="floor-{i}" class="rm-f-floor_field" data-layer="context" data-covered="yes" d="{dd(P(s))}"/>'
g('caves','Caves',[f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join(dd(r) for r in (Rout,H1,H2,H3,H4))}"/>'])
late=[]; nn=[37]; nb=[0]
def lx(p,layer='walls'):
    nn[0]+=1; return f'<path id="ledge-{nn[0]}" class="rm-s-wall" data-layer="{layer}" d="{dd(p,False)}"/>'
def hit(p,o,rims):
    dx,dy=(o[0]>p[0])-(o[0]<p[0]),(o[1]>p[1])-(o[1]<p[1]); best=None
    for r in rims:
        for a,b in zip(r,r[1:]):
            k=1 if dx else 0
            if a[k]==b[k] or not min(a[k],b[k])<=o[k]<=max(a[k],b[k]): continue
            u=a[1-k]+(b[1-k]-a[1-k])*(o[k]-a[k])/(b[k]-a[k]); d=(u-o[1-k])*(dx or dy)
            if -3<d<12 and (best is None or d<best[0]): best=(d,(round(u),o[1]) if dx else (o[0],round(u)))
    assert best,(p,o); return best
def logs(LL,rims):
    o=[]
    for rect,gl in LL:
        nb[0]+=1; o.append(f'<path id="floor-{7+nb[0]}" class="rm-f-floor_built" data-layer="floor-L1" d="{dd(rect)}"/>')
        for p,q in gl:
            d,e=hit(p,q,rims); o.append(lx([p,q if d>=5 else e],'walls-hidden'))
            if d>=5: o.append(lx([q,e]))
    return o
led=[L_up,L_lo,S1,S2,S3,S4]; more=[C_nw,C_ne,C_se,C_sw,T_n,T_s,T_e1,T_e2]
g('west-hall','West hall',[w(x) for x in (Wn,Ws,We1,We2)]+[l(x) for x in led]+[lx(x) for x in more]+logs(LOG.values(),(Wn,Ws,We1,We2)))
g('east-hall','East hall',[w(x) for x in (En,Es,Ee1,Ee2)]+[l(T(E_,x)) for x in led]+[lx(T(E_,x)) for x in more]+logs([TL(E_,x) for x in LOG.values()],(En,Es,Ee1,Ee2)))
# the south-west corner of the south hall mirrors its south-east one
M_=lambda x,y:(y,2048-x)
sled=[T(S_,L_up),T(S_,L_lo[:4])+[(985,1216),(981,1218)],T(S_,S1),T(S_,S2),T(S_,S3),T(M_,S1)]
smore=[T(S_,x) for x in (C_nw,C_ne,C_se,T_n,T_e1,T_e2)]+[T(M_,C_nw),T(S_,T_s[:3])+[(960,1193),(956,1197)]]
slog=[TL(S_,LOG[k]) for k in ('nw_t','nw_l','ne_t','ne_r','se_r','se_b')]+[TL(M_,LOG[k]) for k in ('nw_t','nw_l')]
g('south-hall','South hall',[w(Se+rev(Sw)),w(Sn1),w(Sn2)]+[l(x) for x in sled]+[lx(x) for x in smore]+logs(slog,(Se+rev(Sw),Sn1,Sn2)))
quad=[lambda x,y:(x,y),lambda x,y:(2048-y,x),lambda x,y:(y,2048-x),mxy]
g('middle-hall','Middle hall',[w(x) for x in (Mnw,Mne,Mse,Msw)]+[l(T(f,x)) for f in quad for x in (mC,st)]+[l(mound,True),l(mound2),l(top,True)]+[lx(T(f,x)) for f in quad for x in (mL,mT)]+logs([TL(f,x) for f in quad for x in mLOG],(Mnw,Mne,Mse,Msw)))
def tun(i,name,keys,c,ls=()): g(i,name,[w(t[k]) for k in keys]+[l(P(x)) for x in ls]+c)
tun('hall-tunnels','Tunnels between the halls',['midW_n','midW_s','midE_n','midE_s','midS_w','midS_e'],[])
tun('north-tunnels','North tunnels',['nw_o','nw_w','n_l','n_ring','ne_ring','ne_ch','ne_e'],[ctx(2,"826,863 838,863 838,828 826,828"),ctx(3,"1083,736 1093,736 1093,702 1083,702"),ctx(4,"1186,890 1186,902 1221,902 1221,890")],["886,883 887,888 892,895 899,901 906,904","1162,883 1160,889 1155,896 1149,901 1143,903","1021,837 1024,840 1030,841 1035,844","1012,907 1018,904 1026,902","897,829 902,824 907,821","1149,834 1145,838 1141,843"])
tun('south-west-tunnels','South-west tunnels',['stubSW_w','stubSW_e','sw_out','sw_in'],[ctx(5,"826,1122 838,1122 838,1157 826,1157")],["886,1139 889,1145 894,1150"])
tun('south-east-tunnels','South-east tunnels',['se_s','se_e','se_n'],[ctx(6,"1184,1275 1184,1285 1219,1285 1219,1275")])
tun('east-tunnel','East tunnel',['e_s','e_n'],[ctx(7,"1275,1122 1285,1122 1285,1087 1275,1087")],["1270,1164 1273,1159 1277,1155"])
# ledge ends stand 1 px clear of the bridges
mv={}
for LL in (list(LOG.values()),[TL(E_,x) for x in LOG.values()],slog,[TL(f,x) for f in quad for x in mLOG]):
    for _,gl in LL:
        for p,q in gl: mv[p]=tuple(a+(a>b)-(a<b) for a,b in zip(p,q))
G=[re.sub(r'(?<=[ML ])(\d+),(\d+)',lambda m:'%d,%d'%mv.get((int(m[1]),int(m[2])),(int(m[1]),int(m[2]))),x) if 0 else '\n'.join(re.sub(r'(\d+),(\d+)',lambda m:'%d,%d'%mv.get((int(m[1]),int(m[2])),(int(m[1]),int(m[2]))),y) if 'id="ledge-' in y else y for y in x.split('\n')) for x in G]
s=open('drawing.svg').read(); s=s[:s.index('</defs>')]+'</defs>\n</svg>'; s=s.replace('</svg>','\n'.join(G)+'\n</svg>')
open('out/drawing.svg','w').write(s)
