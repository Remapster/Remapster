import re, sys
root=sys.argv[1]
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def M(pts): return [(2048-x,y) for x,y in pts]
A={}  # area -> (name, floors[(cls,layer,pts)], walls[(pts,closed)])
def area(k,n): A[k]=(n,[],[])
def floor(k,s,cls='built',layer='floor-L0'): A[k][1].append((cls,layer,P(s)))
def wall(k,s,closed=False): A[k][2].append((P(s),closed))
area('hub','Hub')
hubL="998,1037 992,1037 992,1043 979,1043 979,1056 973,1056 973,1082 979,1082 979,1094 973,1094 973,1120 979,1120 979,1133 992,1133 992,1139 1018,1139 1018,1133"
l=P(hubL)
A['hub'][1].append(('built','floor-L0',l+M(l)[::-1][:-1]+P("1030,1037 1030,1043 1018,1043 1018,1037")))
wall('hub',"998,1037 992,1037 992,1043 979,1043 979,1056 973,1056 973,1062")
wall('hub',"973,1075 973,1082 979,1082 979,1094 973,1094 973,1101")
wall('hub',"973,1114 973,1120 979,1120 979,1133 992,1133 992,1139 998,1139")
A['hub'][2].extend([(M(w),c) for w,c in A['hub'][2][:]])
wall('hub',"1011,1037 1018,1037 1018,1043 1030,1043 1030,1037 1050,1037")
A['hub'][2].pop(3)
A['hub'][2].insert(3,(P("1011,1037 1018,1037 1018,1043 1030,1043 1030,1037 1056,1037 1056,1043 1069,1043 1069,1056 1075,1056 1075,1062"),False)); A['hub'][2].pop()
wall('hub',"1011,1139 1018,1139 1018,1133 1030,1133 1030,1139 1037,1139")
area('stable-north','North stable (Jeuno)')
floor('stable-north',"986,746 998,746 998,845 1011,845 1011,896 1018,896 1018,870 1058,870 1058,934 1018,934 1018,928 1011,928 1011,947 1037,947 1043,954 1043,966 1037,973 1011,973 1011,979 998,979 998,1002 1011,1002 1011,1037 998,1037 998,1014 986,1014 986,979 973,979 973,845 986,845")
floor('stable-north',"954,746 986,746 986,758 954,758",layer='context')
wall('stable-north',"986,758 986,845 973,845 973,979 986,979 986,1014 998,1014 998,1037")
wall('stable-north',"986,746 998,746 998,845 1011,845 1011,896 1018,896 1018,870 1058,870 1058,934 1018,934 1018,928 1011,928 1011,947 1037,947 1043,954 1043,966 1037,973 1011,973 1011,979 998,979 998,1002 1011,1002 1011,1037")
area('stable-northwest',"North-west stable (San d'Oria)")
floor('stable-northwest',"746,1040 758,1040 758,1050 781,1050 781,1037 832,1037 832,1030 806,1030 806,990 870,990 870,1030 864,1030 864,1037 883,1037 883,1011 890,1005 902,1005 909,1011 909,1037 915,1037 915,1050 950,1050 950,1062 973,1062 973,1075 938,1075 938,1062 915,1062 915,1075 781,1075 781,1062 746,1062")
floor('stable-northwest',"746,1011 758,1011 758,1040 746,1040",layer='context')
wall('stable-northwest',"758,1040 758,1050 781,1050 781,1037 832,1037 832,1030 806,1030 806,990 870,990 870,1030 864,1030 864,1037 883,1037 883,1011 890,1005 902,1005 909,1011 909,1037 915,1037 915,1050 950,1050 950,1062 973,1062")
wall('stable-northwest',"746,1040 746,1062 781,1062 781,1075 915,1075 915,1062 938,1062 938,1075 973,1075")
area('stable-southwest','South-west stable (Bastok)')
floor('stable-southwest',"720,1105 733,1105 733,1114 781,1114 781,1101 915,1101 915,1114 938,1114 938,1101 973,1101 973,1114 950,1114 950,1126 915,1126 915,1139 909,1139 909,1165 902,1171 890,1171 883,1165 883,1139 864,1139 864,1146 870,1146 870,1186 806,1186 806,1146 832,1146 832,1139 781,1139 781,1126 720,1126")
floor('stable-southwest',"720,1075 733,1075 733,1105 720,1105",layer='context')
wall('stable-southwest',"733,1105 733,1114 781,1114 781,1101 915,1101 915,1114 938,1114 938,1101 973,1101")
wall('stable-southwest',"720,1105 720,1126 781,1126 781,1139 832,1139 832,1146 806,1146 806,1152")
wall('stable-southwest',"973,1114 950,1114 950,1126 915,1126 915,1139 909,1139 909,1165 902,1171 890,1171 883,1165 883,1139 864,1139 864,1146 870,1146 870,1186 806,1186 806,1165")
area('desk-hall','Desk hall')
floor('desk-hall',"973,1197 1075,1197 1075,1242 1037,1242 1037,1235 1011,1235 1011,1242 973,1242")
floor('desk-hall',"998,1139 1011,1139 1011,1174 998,1174 998,1197 986,1197 986,1162 998,1162")
A['desk-hall'][1].append(('built','floor-L0',M(A['desk-hall'][1][-1][2])))
wall('desk-hall',"998,1139 998,1162 986,1162 986,1197 973,1197 973,1222")
wall('desk-hall',"1050,1139 1050,1162 1062,1162 1062,1197 1075,1197 1075,1222")
wall('desk-hall',"1011,1139 1011,1174 998,1174 998,1197 1050,1197 1050,1174 1037,1174 1037,1139")
wall('desk-hall',"973,1235 973,1242 1011,1242 1011,1235 1037,1235 1037,1242 1075,1242 1075,1235")
area('race-hall-west','West race hall')
k='race-hall-west'
floor(k,"806,1152 771,1152 771,1216 822,1216 822,1229 794,1229 794,1275 814,1275 814,1266 844,1266 844,1275 865,1275 865,1266 895,1266 895,1275 915,1275 915,1248 950,1248 950,1235 973,1235 973,1222 938,1222 938,1235 915,1235 915,1229 835,1229 835,1203 784,1203 784,1165 806,1165")
floor(k,"781,1275 814,1275 814,1266 844,1266 844,1275 865,1275 865,1266 895,1266 895,1275 928,1275 928,1293 896,1293 890,1290 871,1290 865,1293 844,1293 838,1290 819,1290 813,1293 781,1293",cls='field')
floor(k,"848,1293 861,1293 861,1325 848,1325",cls='field',layer='context')
wall(k,"806,1152 771,1152 771,1216 822,1216 822,1229 794,1229 794,1275")
wall(k,"806,1165 784,1165 784,1203 835,1203 835,1229 915,1229 915,1235 938,1235 938,1222 973,1222")
wall(k,"973,1235 950,1235 950,1248 915,1248 915,1275")
wall(k,"848,1293 844,1293 838,1290 819,1290 813,1293 781,1293 781,1275 814,1275 814,1262")
wall(k,"861,1293 865,1293 871,1290 890,1290 896,1293 928,1293 928,1275 895,1275 895,1262")
wall(k,"844,1262 844,1275 865,1275 865,1262")
wall(k,"829,1262 829,1275"); wall(k,"880,1262 880,1275")
for a,b,n in (('stable-northwest','stable-northeast','North-east stable (Al Zahbi)'),('stable-southwest','stable-southeast','South-east stable (Windurst)'),('race-hall-west','race-hall-east','East race hall')):
    A[b]=(n,[(c,l,M(p)) for c,l,p in A[a][1]],[(M(p),c) for p,c in A[a][2]])
# traced ids: the line that lies longest along each wall
T=[]
for m in re.finditer(r'id="(wall-t\w+)"[^>]*? d="([^"]+)"',open(root+'/walls.svg').read()):
    T.append((m[1],[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',m[2])]))
def samples(p):
    for (a,b),(c,d) in zip(p,p[1:]):
        n=max(abs(a-c),abs(b-d),1)
        for i in range(n): yield a+(c-a)*i/n, b+(d-b)*i/n
def score(t,w):
    ws=list(samples(w)); return sum(any(abs(x-u)+abs(y-v)<3 for u,v in ws) for x,y in samples(t))
allw=[(k,i,p) for k,(n,f,w) in A.items() for i,(p,c) in enumerate(w)]
pairs=sorted(((score(t,p),tid,k,i) for tid,t in T for k,i,p in allw),reverse=True)
ids={};used=set()
for s,tid,k,i in pairs:
    if s<8 or tid in used or (k,i) in ids: continue
    ids[k,i]=tid; used.add(tid)
src=open(root+'/drawing.svg').read(); head=src[:src.index('</defs>')+7]
out=[head];n=f=0
D=lambda p:'M'+' L'.join(f'{x},{y}' for x,y in p)
for k,(name,fl,ws) in A.items():
    out.append(f'<g id="{k}" data-name="{name}">')
    for c,l,p in fl:
        f+=1; out.append(f'<path id="floor-{f}" class="rm-f-floor_{c}" data-layer="{l}"{chr(32)+'data-covered='+chr(34)+'no'+chr(34) if l=='context' else ''} d="{D(p)} Z"/>')
    for i,(p,c) in enumerate(ws):
        if (k,i) in ids: d=ids[k,i]
        else: n+=1; d=f'wall-{n}'
        out.append(f'<path id="{d}" class="rm-s-wall_built" data-layer="walls" d="{D(p)}"/>')
    out.append('</g>')
open(root+'/out/drawing.svg','w').write('\n'.join(out)+'\n</svg>\n'); print(len(allw),'walls',len(ids),'traced ids')
