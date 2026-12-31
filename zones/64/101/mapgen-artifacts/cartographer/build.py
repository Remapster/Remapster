import math,re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
D=lambda pts,z=False:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
# tunnel, west to east; the door frame's blocks are cut out of the floor
tn1=P("506,832 508,852 515,862 533,877 565,880 577,874 586,874 598,880 616,884 633,880 688,878 714,894 730,900 740,909 757,935 763,950 763,978 770,991 789,1005 802,1006")
fn=P("802,1006 802,1014 814,1014 814,1007")
tn2=P("814,1007 850,1008 872,1006 881,997 880,967")
ts1=P("470,832 486,864 494,883 508,891 528,908 541,914 564,914 577,911 579,904 586,903 591,911 606,918 618,926 632,921 652,913 700,915 712,924 725,942 727,967 742,992 750,1011 768,1024 782,1036 802,1042")
fs=P("802,1042 802,1034 814,1034 814,1043")
ts2=P("814,1043 846,1045 860,1041 874,1045 879,1072 888,1081")
hn=P("880,967 903,967 908,975 919,977 922,987 942,1004 956,1008 966,997 979,990 992,988 1022,991 1051,1000 1060,1000")
hs=P("888,1081 903,1070 919,1070 928,1063 931,1051 985,1053 1004,1048 1018,1040 1030,1038 1061,1044")
an=P("1060,1000 1070,986 1078,977 1094,967 1109,960")
as_=P("1061,1044 1068,1059 1080,1068 1084,1076 1106,1085 1110,1096")
ae=P("1135,960 1157,971 1173,984 1184,1004 1186,1021 1181,1043 1179,1054 1157,1078 1136,1087 1134,1096")
nl=P("1109,960 1108,933 1111,921 1107,912 1107,902 1110,882 1116,880")
nr=P("1128,880 1134,882 1132,910 1135,934 1135,960")
sl=P("1110,1096 1111,1120 1110,1160 1112,1168 1116,1168")
sr=P("1134,1096 1133,1127 1137,1139 1134,1160 1132,1168 1128,1168")
def disc(cy,s): # open at the bridge; s=+1: bridge to the south
    c=[]
    for i in range(1,12):
        a=math.radians(90*s+30*i*s); c.append((round(1122+25*math.cos(a)),round(cy+25*math.sin(a))))
    y=cy+24*s
    return [(1116,y)]+c+[(1128,y)] if c[0][0]<1122 else [(1128,y)]+c+[(1116,y)]
dn=disc(832,1); ds=disc(1216,-1)
def bridge(d,yr):
    a,b=d[0],d[-1]; return [(a[0],yr),a],[(b[0],yr),b]
bn=bridge(dn,880); bs=bridge(ds,1168)
low_n=P("1110,882 1095,876 1085,865 1073,853 1051,843 1033,839 1019,843 1008,851 994,851 966,854 950,848 930,833 907,822 874,821 835,831 831,813 871,802 903,802 924,804 948,815 968,833 980,835 1006,830 1032,820 1045,810 1075,809 1084,799 1094,788 1119,787 1138,785 1147,793 1157,797 1168,812 1173,831 1166,848 1157,866 1148,877 1134,882")
low_s=P("1112,1168 1095,1172 1085,1183 1073,1195 1051,1205 1033,1209 1019,1205 1008,1197 994,1197 966,1194 950,1200 930,1215 907,1226 874,1227 835,1217 831,1235 871,1246 908,1246 924,1244 948,1233 968,1215 980,1213 1006,1218 1032,1228 1045,1238 1075,1239 1084,1249 1094,1260 1119,1261 1138,1263 1147,1255 1157,1251 1168,1236 1173,1217 1166,1200 1157,1182 1148,1171 1132,1168")
j=lambda *a:[p for i,l in enumerate(a) for p in (l if i==0 else l[1:])]
F='rm-f-floor_field';B='rm-f-floor_built';W='rm-s-wall';WB='rm-s-wall_built'
out=[]
def g(i,n,items): out.append(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(items)+'\n</g>')
def fl(i,p,c=F): return f'<path id="{i}" class="{c}" data-layer="floor-L0" d="{D(p,True)}"/>'
def wl(i,p,c=W,u=False): return f'<path id="{i}" class="{c}" data-layer="walls"'+(' data-unreached="1"' if u else '')+f' d="{D(p)}"/>'
R=lambda l:l[::-1]
g('low-ways','Low ways',[fl('floor-low-north',low_n),fl('floor-low-south',low_s),
 wl('wall-t5448e',low_n,W,True),wl('wall-tc7ee6',low_s,W,True)])
north=j(tn1,fn,tn2); south=j(ts1,fs,ts2)
g('tunnel','Tunnel',[fl('floor-tunnel',north+R(south)),
 wl('wall-t5e470',tn1),wl('wall-frame-north',fn,WB),wl('wall-tunnel-north-east',tn2),
 wl('wall-tf4851',ts1),wl('wall-frame-south',fs,WB),wl('wall-tunnel-south-east',ts2),
 wl('wall-tunnel-end',[ts1[0],tn1[0]])])
g('bridge-hall','Bridge hall',[fl('floor-bridge-hall',hn+R(hs)),wl('ledge-t70490',hn),wl('ledge-t1b805',hs)])
g('arena','Arena',[fl('floor-arena',j(an,nl)+j(nr,ae)+[(1110,1096)]+R(as_)[1:]),
 wl('ledge-arena-north-west',an),wl('ledge-arena-south-west',as_),wl('ledge-t2bc1d',ae),
 wl('wall-t50bb0',[(1110,1096),(1134,1096)],WB)])
g('north-platform','North platform',[fl('floor-north-platform',bn[0][:1]+dn+bn[1][:1],B),
 wl('ledge-north-ramp-west',nl),wl('ledge-north-ramp-east',nr),wl('wall-t287bc',j(bn[0],dn,R(bn[1])),WB)])
g('south-platform','South platform',[fl('floor-south-ramp',sl+R(sr)),fl('floor-south-platform',bs[0][:1]+ds+bs[1][:1],B),
 wl('ledge-south-ramp-west',sl,W,True),wl('ledge-south-ramp-east',sr,W,True),wl('wall-tb1d38',j(bs[0],ds,R(bs[1])),WB,True)])
txt='\n'.join(out)
n=0
for i in re.findall(r'<path id="([^"]+)"',txt):
    k,r=i.split('-',1)
    if re.fullmatch(r't[0-9a-f]{5}',r): continue
    n+=1; txt=txt.replace(f'id="{i}"',f'id="{k}-{n}"')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',txt+'\n</svg>'))
