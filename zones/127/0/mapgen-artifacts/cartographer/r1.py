p='out/drawing.svg'; L=open(p).read().split('\n')
def sub(i,*prs):
    n=[k for k,l in enumerate(L) if 'id="%s"'%i in l]; assert len(n)==1,i; k=n[0]
    for a,b in prs:
        assert L[k].count(a)==1,(i,a,L[k].count(a)); L[k]=L[k].replace(a,b)
    return k
CW1="970,985 979,997 991,1008 1006,1017 1010,1021 1020,1031 1030,1039 1040,1044 1052,1048 1061,1054 1074,1064 1083,1071 1096,1076 1109,1082 1117,1087 1130,1097".split()
CW2="1242,1135 1256,1135 1268,1139 1282,1145 1292,1148 1306,1148 1320,1147 1332,1145 1344,1140 1356,1136 1365,1135 1370,1135".split()
def j(a): return ' L'.join(a)
cw1_back=CW1[CW1.index('1061,1054'):CW1.index('1117,1087')+1][::-1]   # floor edge runs 1121,1106 -> 1058,1043
sub('floor-1',
 ('L1369,1145 L1370,1144 L1364,1134 L1356,1128','L1369,1145 L1365,1135 L1356,1128'),
 ('L1264,1132 L1260,1136 L1254,1144','L1264,1132 L1256,1135 L1254,1144'),
 ('L1121,1106 L1122,1103 L1110,1085 L1090,1075 L1066,1054 L1058,1043','L1121,1106 L1118,1097 L'+j(cw1_back)+' L1058,1043'),
 ('L992,997 L984,1000 L970,998','L992,997 L979,997 L970,998'))
sub('wall-1',('M970,998','M979,997 L970,998'))
sub('wall-2',('M992,997','M979,997 L992,997'),('L1058,1043','L1058,1043 L1061,1054'))
sub('wall-3',('M1264,1132','M1256,1135 L1264,1132'),('L1356,1128','L1356,1128 L1365,1135'))
sub('wall-t12180',('M1254,1144','M1256,1135 L1254,1144'),('L1121,1106','L1121,1106 L1118,1097 L1117,1087'))
sub('wall-tee0e1',('L1369,1145','L1369,1145 L1365,1135'))
# boulder: both ends on the chain wall; its hole closes along it
arc="1010,1021 1004,1027 999,1031 996,1036 998,1040 1005,1041 1012,1039 1020,1031".split()
k=sub('ledge-t0d5c0',('M1005,1030 L999,1031 L996,1036 L998,1040 L1005,1041 L1012,1039','M'+j(arc)))
import re
k=[n for n,l in enumerate(L) if 'id="floor-1"' in l][0]
parts=re.search(r' d="([^"]*)"',L[k]).group(1).split(' M'); h=[x for x in parts if '1005,1030' in x]; assert len(h)==1
def ar(r):
    q=[tuple(map(int,x.split(','))) for x in r]; return sum(q[i][0]*q[(i+1)%len(q)][1]-q[(i+1)%len(q)][0]*q[i][1] for i in range(len(q)))
old=re.findall(r'\d+,\d+',h[0]); new=arc if ar(arc)*ar(old)>0 else arc[::-1]
L[k]=L[k].replace(h[0],j(new)+' Z')
# far cliffs run up to the north chains
sub('wall-5',('M462,872','M462,869 L458,873')); sub('wall-6',('M462,866','M462,869'),('L543,853','L547,851'))
sub('wall-7',('M545,853','M547,851'),('L678,850','L680,845')); sub('wall-8',('M682,842','M680,845'),('L792,840','L796,846')); sub('wall-9',('M796,850','M796,846'))
sub('floor-5',('data-layer="context"','data-layer="context" data-covered="no"'))
k=[n for n,l in enumerate(L) if 'id="ledge-t0d5c0"' in l][0]
L[k+1:k+1]=['<path id="%s" class="rm-s-wall" data-layer="walls" d="M%s"/>'%(i,j(c)) for i,c in (('chain-wall-1',CW1),('chain-wall-2',CW2))]
open(p,'w').write('\n'.join(L))
