import re,math
def P(t): return [tuple(map(int,q.split(','))) for q in t.split()]
src=open('walls.svg').read()
T={i:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)] for i,d in re.findall(r'id="(wall-t\w+)".*? d="([^"]+)"',src)}
def dp(p,tol):
    if len(p)<3:return p
    a,b=p[0],p[-1];L=math.dist(a,b)
    def dist(q):
        if L==0:return math.dist(a,q)
        t=max(0,min(1,((q[0]-a[0])*(b[0]-a[0])+(q[1]-a[1])*(b[1]-a[1]))[path]))
        return math.dist(q,(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
    k=max(range(1,len(p)-1),key=lambda i:dist(p[i]))
    if dist(p[k])<=tol:return [a,b]
    return dp(p[:k+1],tol)[:-1]+dp(p[k:],tol)
s=lambda p:dp(p,1.3)
def part(p,a,b): return p[p.index(a):p.index(b)+1]
def P_(t): return [tuple(map(int,q.split(','))) for q in t.split()]
T['wall-tee0e1'].remove((1563,1167)); T['wall-tee0e1'].remove((1559,1166))
a=[q for q in T['wall-t16f01'] if q not in P('557,966 554,970 554,973 551,976 553,979')]; b=T['wall-t8fcf9']; c=T['wall-t03e93']; e=T['wall-tee0e1']
hallN=s(P('970,998 966,998')+part(a,(957,999),(859,921)))
tunN_n=P('859,921 845,920 822,923 806,920')
platN=s(part(a,(806,920),(557,979))[:-1]+T['wall-tfdb21'][::-1]+[(621,1045)]+c[2:][:c.index((737,1067))-1])
tunS_s=s(part(c,(737,1067),(810,1061))+[(816,1063)])
tunS_n=P('805,1051 788,1054 774,1050 755,1051 733,1045')
platE=s(part(b,(733,1045),(801,939)))
tunN_s=s(part(b,(801,939),(857,941)))
isl=s(part(b,(857,941),(818,1048))+[(805,1051)])
southW=s(T['wall-td8fe2']+T['wall-tcd3f7'][::-1]+P('1591,1127 1603,1127'))
exitN=s(P('1603,1114')+part(e,(1580,1114),(1369,1145)))
mid=s(P('1254,1144')+T['wall-t12180']+P('1118,1116 1121,1106'))
backW=P('992,997 1004,1002 1012,1002 1022,999 1030,1000 1038,1002 1044,1010 1048,1011 1050,1020 1050,1031 1053,1038 1058,1043')
backE=P('1264,1132 1268,1128 1285,1126 1292,1122 1306,1122 1319,1124 1326,1128 1345,1126 1356,1128')
out=[]
def el(area,layer,cls,id,p,closed=False,x=''):
    out.append((area,f'<path id="{id}" class="{cls}" data-layer="{layer}"{x} d="M'+' L'.join(f'{u},{v}' for u,v in p)+(' Z' if closed else '')+'"/>'))
F='rm-f-floor_field';W='rm-s-wall';U=' data-unreached="1"'
el('halls','floor-L0',F,'floor-1',exitN+[(1370,1144),(1364,1134)]+backE[::-1]+[(1260,1136)]+mid+P('1122,1103 1110,1085 1090,1075 1066,1054')+backW[::-1]+P('984,1000')+hallN+isl+southW,True)
el('plateau','floor-L0',F,'floor-2',platN+platE,True)
el('tunnels','floor-L0','rm-f-paper','floor-3',tunN_n+tunN_s,True)
el('tunnels','floor-L0','rm-f-paper','floor-4',tunS_s+tunS_n,True)
el('way-to-qufim-island','context',F,'floor-5',P('1603,1114 1627,1116 1643,1116 1643,1130 1620,1130 1603,1127'),True)
el('halls','walls',W,'wall-1',hallN)
el('halls','walls',W,'wall-t8fcf9',isl)
el('halls','walls',W,'wall-td8fe2',southW)
el('halls','walls',W,'wall-tee0e1',exitN)
el('halls','walls',W,'wall-t12180',mid)
el('halls','walls',W,'wall-2',backW,x=U)
el('halls','walls',W,'wall-3',backE,x=U)
el('halls','walls',W,'ledge-t2fda2',P('1037,1075 1043,1071 1050,1072 1052,1076 1049,1081 1042,1082'),True)
el('halls','walls',W,'ledge-t6ecab',P('1264,1190 1268,1188 1273,1190 1274,1197 1272,1202 1267,1203 1263,1197'),True)
el('halls','walls',W,'ledge-1',P('1287,1170 1291,1165 1295,1166 1297,1172 1294,1179 1289,1178'),True)
el('halls','walls',W,'ledge-t0d5c0',P('1005,1030 999,1031 996,1036 998,1040 1005,1041 1012,1039'))
el('plateau','walls',W,'wall-t16f01',platN)
el('plateau','walls',W,'wall-4',platE)
for i,p in enumerate((tunN_n,tunN_s,tunS_n,tunS_s)): el('tunnels','walls','rm-s-trail',f'wall-{i+12}',p)
hi=[
'462,872 445,880 430,882 430,899 436,912 452,914 464,921 474,931 486,943 494,956 495,970 500,978 521,979 532,988 538,1000 533,1013 532,1028 539,1042 541,1054 554,1064 572,1068 585,1064 598,1064 612,1072 620,1084 622,1098 630,1106 645,1107 657,1118 668,1135 682,1142 687,1153 683,1166 687,1185 692,1200 687,1215 689,1227 700,1234 722,1232 745,1238 765,1235 782,1238 793,1250 804,1262 815,1279',
'462,866 472,856 486,842 493,830 493,818 508,813 523,812 529,824 530,840 536,848 543,853',
'545,853 553,857 572,853 588,853 602,843 622,842 635,850 648,853 655,857 666,853 678,850',
'682,842 686,830 686,819 700,815 715,810 727,795 738,786 750,775 750,755 764,750 780,749 786,762 786,778 793,795 788,815 786,828 792,840',
'796,850 808,860 817,873 838,879 850,877 860,869 874,878 888,880 905,877 913,890 915,902 906,911 890,915 878,925 870,930',
None,
'875,1167 880,1184 890,1195 902,1202']
near=min(isl,key=lambda q:math.dist(q,(856,975)))
hi[5]=f'{near[0]},{near[1]} 838,977 822,980 812,990 797,1002 787,1013 787,1026 796,1040 805,1051'
print(near,(870,930) in hallN,(875,1167) in southW)
for i,p in enumerate(hi): el('high-ground','walls',W,f'wall-{i+5}',P(p),x=U)
svg=open('drawing.svg').read()
head=svg[:svg.index('</defs>')+7]
names={'halls':'Halls','plateau':'Plateau','tunnels':'Tunnels to the plateau','high-ground':'High ground','way-to-qufim-island':'Way to Qufim Island'}
body=''.join(f'<g id="{k}" data-name="{n}">\n'+'\n'.join(x for ar,x in out if ar==k)+'\n</g>\n' for k,n in names.items())
open('out/drawing.svg','w').write(head+'\n'+body+'</svg>\n')
