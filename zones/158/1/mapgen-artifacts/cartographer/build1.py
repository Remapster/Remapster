import re,math
src=open('out/drawing.svg').read()
head=src[:src.index('</defs>')+7]
W='rm-s-wall_built'
def g(id,name,items): return f'<g id="{id}" data-name="{name}">\n'+'\n'.join(items)+'\n</g>'
def w(id,d,layer='walls',extra=''): return f'<path id="{id}" class="{W}" data-layer="{layer}"{extra} d="{d}"/>'
def f(id,d,layer='floor-L0',extra=''): return f'<path id="{id}" class="rm-f-floor_built" data-layer="{layer}"{extra} d="{d}"/>'
R=55
def on(cx,cy,x=None,y=None,s=1):
    if x is not None: return x, round(cy+s*math.sqrt(R*R-(x-cx)**2))
    return round(cx+s*math.sqrt(R*R-(y-cy)**2)), y
def A(p,large=0,sweep=1,r=R): return f' A{r},{r} 0 {large} {sweep} {p[0]},{p[1]}'
# --- hall outline (clockwise), door gap between (1044,929) and (1058,915)
hall_a='M1058,915 L1067,909'+A((1141,973))+A((1141,1075))+A((1142,1100))+' L1137,1112'
hall_sill='M1137,1112 L1130,1110 L1118,1112 L1112,1122 L1113,1132'
hall_b='M1113,1132 L1105,1141'+A((1075,1141))+A((973,1141))+A((969,1034),1)+' L980,1019 L1004,1005 L1018,983 L1034,967'+A((1036,940))+' L1044,929'
def body(d): return re.sub(r'^M\S+ ?','',d)
hall_floor=hall_a+' '+body(hall_sill)+' '+body(hall_b)+' Z'
alc='M1137,1112 L1144,1119 L1173,1145 L1173,1158 L1158,1173 L1146,1173 L1122,1144 L1113,1132'
out=[]
out.append(g('great-hall','Great hall',[f('floor-hall',hall_floor),w('wall-t8e5be',hall_a),w('wall-hall-sill',hall_sill),w('wall-tdb5c2',hall_b)]))
out.append(g('alcove','Alcove',[w('wall-t97bd2',alc)]))
# --- north-west hall c(832,832): mouths SW (to west corridor) and SE (to middle corridor)
nw_a='M783,857'+A((832,777))+A((887,832))+A((873,868))          # SW mouth, north side -> round -> SE mouth, east side
nw_b='M856,882'+A((799,876))            # SE mouth, south side -> SW mouth, south side
out.append(g('north-west-hall','North-west hall',[
 f('floor-nw-hall','M783,857'+A((832,777))+A((887,832))+A((873,868))+' L856,882'+A((832,887))+A((799,876))+' Z'),
 w('wall-nw-south','M856,882'+A((832,887))+A((799,876))),
 w('ledge-t2dda8','M828,837 L818,826 L804,823 L797,812 L803,801 L816,797 L825,804 L828,816 L838,827')]))
# --- middle corridors
c_n='M873,868 L884,882 L1010,882 L1010,793 L1024,766 L1050,754 L1172,754 L1187,761 L1194,781'
c_s='M856,882 L863,904 L873,910 L1007,910 L1019,929 L1036,940'
c_i='M1178,792 L1168,782 L1052,782 L1038,794 L1038,880 L1057,889 L1067,909'
out.append(g('middle-corridors','Middle corridors',[
 f('floor-middle',c_n+' L1178,792 '+body(c_i)+' L1058,915 L1044,929 L1036,940 L1019,929 L1007,910 L873,910 L863,904 L856,882 Z'),
 w('wall-nw-and-middle',"M758,973 L754,973 L754,880 L783,857" if False else nw_a+' '+body(c_n)+A((1216,777))+A((1271,832))+A((1265,857))),
 w('wall-td1dc0',c_s),w('wall-t7e186',c_i)]))
# --- north-east hall c(1216,832)
ne_in='M1178,792'+A((1161,832),0,0)+A((1216,887),0,0)+A((1249,876),0,0)
out.append(g('north-east-hall','North-east hall',[
 f('floor-ne-hall','M1194,781'+A((1216,777))+A((1271,832))+A((1265,857))+' L1249,876'+A((1216,887))+A((1161,832))+A((1178,792))+' Z'),w('wall-ne-south',ne_in)]))
def mir(d):
    # mirror x -> 2048-x, flip arc sweeps
    def arc(m): return f' A{m[1]},{m[2]} 0 {m[3]} {1-int(m[4])} {2048-int(m[5])},{m[6]}'
    parts=re.split(r'( A\d+,\d+ 0 \d \d \d+,\d+)',d)
    r=[]
    for p in parts:
        m=re.match(r' A(\d+),(\d+) 0 (\d) (\d) (\d+),(\d+)',p)
        r.append(arc(m) if m else re.sub(r'([ML])(\d+),',lambda k:f'{k[1]}{2048-int(k[2])},',p))
    return ''.join(r)
# --- west side: corridor, hall c(768,1024), door _4e4, corridor, ramp c(832,1216)
wo='M783,857 L763,860 L754,880 L754,971'+A((713,1024),0,0)+A((754,1077),0,0)+' L759,1078 L759,1082 L754,1082 L754,1168 L761,1186 L777,1197'
wi='M799,876 L791,871 L782,880 L782,971'+A((823,1024))+A((782,1077))+' L777,1078 L777,1082 L782,1082 L782,1164 L794,1177 L806,1166'
def side(s,n,m):
    M=mir if m else (lambda d:d)
    items=[f(f'floor-{s}-side',M(wo+' L806,1166 L794,1177 L782,1164 L782,1082 L777,1082 L777,1078 L782,1077'+A((823,1024),0,0)+A((782,971),0,0)+' L782,880 L791,871 L799,876 Z'))]
    return items,M
it,_=side('west','West',0)
out.append(g('west-side','West corridor and hall',it+[w('wall-t8f2ef',wo),w('wall-t4f9b8',wi)]))
it,M=side('east','East',1)
out.append(g('east-side','East corridor and hall',it+[w('wall-tc4683',mir(wo)),w('wall-east-inner',mir(wi).replace(' L1254,1177 L1242,1166',' L1257,1175'))]))
# --- ramps, west: the way turns clockwise from the north to its end at y 1216
ring='L820,1160 L842,1159 L864,1166 L880,1184 L889,1206 L888,1230 L880,1250 L866,1265 L846,1273 L826,1272 L802,1265 L786,1253 L777,1238 L774,1216'
rw_floor='M777,1197 L806,1166 '+ring+' Z'
out.append(g('west-ramp','West ramp',[
 f('floor-west-ramp',rw_floor),
 f('floor-west-ramp-top','M774,1216 L813,1216 L814,1224 L819,1231 L779,1240 L776,1236 Z','floor-L1'),
 w('wall-t4eafa','M806,1166 '+ring),
 w('wall-west-foot','M777,1197 L774,1216'),
 f('floor-w-ctx','M774,1216 L777,1197 L785,1183 L820,1200 L814,1208 L813,1216 Z','context'),
 w('wall-w-under','M780,1232 L813,1222','walls-hidden'),
 w('wall-td055c','M813,1216 L814,1224 L822,1232 L832,1235 L842,1232 L850,1224 L851,1212 L845,1202 L832,1198')]))
# east: the way turns the other way and ends farther on, at x 1216 in the north
re_ring='M1242,1166 L1228,1160 L1206,1159 L1184,1166 L1168,1184 L1159,1206 L1160,1230 L1168,1250 L1182,1265 L1202,1273 L1222,1272 L1246,1265 L1262,1253 L1271,1238 L1274,1216 L1271,1197'
out.append(g('east-ramp','East ramp',[
 f('floor-east-ramp',re_ring+' L1267,1188 L1257,1175 Z'),
 f('floor-east-ramp-top','M1216,1159 L1228,1160 L1242,1166 L1257,1175 L1267,1188 L1271,1197 L1274,1216 L1271,1238 L1269,1240 L1229,1231 L1234,1224 L1235,1212 L1229,1202 L1216,1198 Z','floor-L1'),
 w('wall-t2a955',re_ring),
 w('wall-t6acdd','M1216,1198 L1203,1202 L1197,1212 L1198,1224 L1206,1232 L1216,1235 L1226,1232 L1234,1224 L1235,1212 L1229,1202 Z'),
 w('wall-td3679','M1242,1166 L1257,1175 L1267,1188 L1271,1197'),
 f('floor-e-ctx','M1216,1159 L1206,1159 L1184,1166 L1203,1202 L1216,1198 Z','context'),
 w('wall-e-under','M1268,1232 L1235,1222','walls-hidden')]))
n=[0]
def rid(m):
    i=m[1]
    if re.match(r'(wall|ledge)-t[0-9a-f]{4,5}$',i): return m[0]
    n[0]+=1; return f'<path id="{i.split("-")[0]}-{n[0]}"'
out=[re.sub(r'<path id="([^"]+)"',rid,o) for o in out]
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(out)+'\n</svg>\n')
