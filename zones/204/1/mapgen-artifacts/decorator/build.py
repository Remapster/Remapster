import math
A={k:[] for k in('halls','stair-rooms','basins','ways-out')}
def ln(a,id,p): A[a].append(f'<path id="{id}" data-layer="stairs" class="rm-s-stair" d="'+' '.join(f'M{x0} {y0} L{x1} {y1}' for x0,y0,x1,y1 in p)+'"/>')
# "One line per tread": every tread its own element
def st(a,id,ls):
    for i,l in enumerate(ls,1): ln(a,f'{id}-{i}',[l])
def along(pts,t):
    L=[math.dist(p,q) for p,q in zip(pts,pts[1:])];s=t*sum(L)
    for p,q,d in zip(pts,pts[1:],L):
        if s<=d+1e-9: return tuple(round(a+(b-a)*s/d) for a,b in zip(p,q))
        s-=d
def fan(inner,outer,n=4): return [along(inner,i/n)+along(outer,i/n) for i in range(1,n)]
V=lambda xs,a,b:[(x,a,x,b) for x in xs]
H=lambda ys,a,b:[(a,y,b,y) for y in ys]
st('halls','stairs.north',V(range(1088,1109,5),729,743)+fan([(1108,743),(1113,748)],[(1108,729),(1114,729),(1127,742),(1127,748)])+H(range(748,769,5),1113,1127))
st('halls','stairs.east',V(range(1127,1173,5),985,999))
st('halls','stairs.middle',H(range(1024,1045,5),1113,1127)+fan([(1127,1044),(1132,1049)],[(1113,1044),(1113,1050),(1126,1063),(1132,1063)])+V(range(1132,1153,5),1049,1063))
st('halls','stairs.south',V(range(1152,1217,5),1241,1255))
st('halls','stairs.southwest',H(range(1280,1301,5),857,871)+fan([(857,1300),(852,1305)],[(871,1300),(871,1306),(858,1319),(852,1319)])+V(range(852,831,-5),1305,1319))
st('ways-out','stairs.glacier',H(range(1408,1439,5),729,743))
st('stair-rooms','stairs.room-north',V(range(1336,1359,5),826,838))
st('stair-rooms','stairs.room-south',V(range(1336,1359,5),1146,1158))
B={'hall-northwest':'M792 847 L811 861 L811 867 L803 875 L797 875 L783 856 L781 853 L780 848 L784 844 L789 845 Z',
'great-hall-nw':'M936 945 L917 931 L917 925 L925 917 L931 917 L945 936 L947 939 L948 944 L944 948 L939 947 Z',
'great-hall-ne':'M1048 945 L1067 931 L1067 925 L1059 917 L1053 917 L1039 936 L1037 939 L1036 944 L1040 948 L1045 947 Z',
'great-hall-sw':'M936 1039 L917 1053 L917 1059 L925 1067 L931 1067 L945 1048 L947 1045 L948 1040 L944 1036 L939 1037 Z',
'great-hall-se':'M1048 1039 L1067 1053 L1067 1059 L1059 1067 L1053 1067 L1039 1048 L1037 1045 L1036 1040 L1040 1036 L1045 1037 Z',
'south-hall-west':'M744 1231 L725 1245 L725 1251 L733 1259 L739 1259 L753 1240 L755 1237 L756 1232 L752 1228 L747 1229 Z',
'south-hall-east':'M920 1231 L939 1245 L939 1251 L931 1259 L925 1259 L911 1240 L909 1237 L908 1232 L912 1228 L917 1229 Z',
'first-hall':'M744 1329 L725 1315 L725 1309 L733 1301 L739 1301 L753 1320 L755 1323 L756 1328 L752 1332 L747 1331 Z'}
for k,d in B.items(): A['basins'].append(f'<path id="water.{k}" data-layer="water" class="rm-f-pond" d="{d}"/>')
F='M990 975 L992 970 L994 975 A17 17 0 0 1 1009 990 L1014 992 L1009 994 A17 17 0 0 1 994 1009 L992 1014 L990 1009 A17 17 0 0 1 975 994 L970 992 L975 990 A17 17 0 0 1 990 975 Z'
A['halls']+=['<circle id="fountain.step" data-layer="landmarks" class="rm-s-detail" cx="992" cy="992" r="33"/>',
f'<path id="fountain.basin" data-layer="landmarks" class="rm-f-paper" d="{F}"/>',
f'<path id="fountain.water" data-layer="landmarks" class="rm-f-pond rm-s-building" d="{F}"/>',
'<circle id="fountain.spout" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="992" cy="992" r="3"/>']
import re
t=open('decor.svg').read()
for k,v in A.items():
    t=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+'\n'.join(v)+'\n',t)
open('out/decor.svg','w').write(t)
