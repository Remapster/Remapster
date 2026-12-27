import re
W={}
for m in re.finditer(r'<path id="wall-(\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    W[m[1]]=[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m[2])]
def sub(k,a,b,mid):
    p=W[k]; i,j=p.index(a),p.index(b); W[k]=p[:i+1]+mid+p[j:]
sub('t25f6c',(848,1064),(862,1114),[(845,1070),(852,1083),(851,1096),(856,1107)])
W['t7d0c6']=[(1037,1002)]+W['t7d0c6'][W['t7d0c6'].index((1028,1005)):]
sub('t34493',(858,930),(842,938),[(852,937)])
def rdp(p,t=1.2):
    if len(p)<3: return p
    (ax,ay),(bx,by)=p[0],p[-1]; L=((bx-ax)**2+(by-ay)**2)**.5 or 1e-9
    d=[abs((bx-ax)*(ay-y)-(ax-x)*(by-ay))/L if L>1e-6 else ((x-ax)**2+(y-ay)**2)**.5 for x,y in p[1:-1]]
    i=max(range(len(d)),key=d.__getitem__)
    return rdp(p[:i+2],t)[:-1]+rdp(p[i+1:],t) if d[i]>t else [p[0],p[-1]]
def seg(k,a=None,b=None):   # points of a traced line from point a to point b
    p=W[k]; i=p.index(a) if a else 0; j=p.index(b) if b else len(p)-1
    return p[i:j+1] if i<=j else p[j:i+1][::-1]
def area(p): return sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))
def loop(parts):
    o=[]
    for p in parts:
        for q in p:
            if not o or o[-1]!=q: o.append(q)
    if o[0]==o[-1]: o.pop()
    return o
def d(p,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
G=[]
def path(idn,cls,layer,D,extra=''): return f'<path id="{idn}" class="{cls}" data-layer="{layer}"{extra} d="{D}"/>'
n=[0]; f=[0]
def fid(): f[0]+=1; return f'floor-{f[0]}'
def wall(k,p,z=False):
    if k is None: n[0]+=1; k=str(n[0])
    return path('wall-'+k,'rm-s-wall','walls',d(p,z),f' data-trace="cavern"' if k[0]=='t' else '')
def group(gid,name,lines,back,holes,extra,ctx):
    """lines: (id, points) in order round the floor; holes: closed; back: floor detours; ctx: floors past exits"""
    L=[(k,rdp(p)) for k,p in lines]
    fl=loop([p for _,p in L])
    for a,b,mid in back:   # floor goes from a to b by mid, not along the wall
        i,j=fl.index(a),fl.index(b); fl=fl[:i+1]+mid+fl[j:]
    if area(fl)<0: fl=fl[::-1]
    H=[]
    for k,p in holes:
        if len(p)>12 and k!='SKIP': p=rdp(p+[p[0]])[:-1]
        H.append((k,p if area(p)<0 else p[::-1]))
    o=[path(fid(),'rm-f-floor_field','floor-L0',' '.join([d(fl,1)]+[d(p,1) for _,p in H]))]
    for i,c in enumerate(ctx,1): o.append(path(fid(),'rm-f-floor_field','context',d(loop([rdp(s) for s in c]),1)))
    o+=[wall(k,p) for k,p in L]+[wall(k,p,True) for k,p in H if k!='SKIP']+extra
    G.append(f'<g id="{gid}" data-name="{name}">\n'+'\n'.join(o)+'\n</g>')

a=(896,922);b=(896,936)
group('northwest-cave','Northwest Cave',[
 ('t34493',[b]+seg('t34493',(891,936),(842,938))+[(832,942),(828,938)]),
 ('t05d71',seg('t05d71')[::-1]),
 ('tc3eb6',[(670,837)]+seg('tc3eb6')),
 ('te0ab6',[(822,918),(828,915)]+seg('te0ab6',(838,917),(897,922))[:-1]+[a])],
 [((737,774),(739,790),[(741,782)])],[],
 [wall(None,[(737,774),(741,782),(739,790)]),
  wall(None,[(668,812),(682,807),(690,804),(698,803)]),
  wall(None,[(670,833),(684,825),(694,818),(701,811)])],
 [[[a]+seg('te0ab6',(903,923),(921,904))+[(921,896)],[(935,896)]+seg('t34493',(934,900),(913,936))+[b]]])

ISL=[rdp([(1040,1188)]+seg('tcf989',(1046,1186),(873,1182))+[(878,1181)]),rdp(seg('tcd4ba')[::-1]+[(1040,1188)])]
a=(1024,1382);b=(1024,1369);c=(1088,1049);e=(1088,1063)
group('central-caves','Central Caves',[
 ('t25f6c',[a]+seg('t25f6c',(1011,1380),(852,1002))+[(852,996),(862,991)]),
 ('tced96',seg('tced96',(862,991),(907,980))+[(914,975),(922,969)]),
 ('t347d0',seg('t347d0')[::-1]),
 ('t22d5f',[(1142,1004)]+seg('t22d5f')),
 ('t4b539',[(1069,1011)]+seg('t4b539')[::-1]+[(1037,1002)]),
 ('t7d0c6',seg('t7d0c6',(1037,1002),c)),
 ('t24919',[e]+seg('t24919',(1075,1060),(957,1003))),
 ('taa9a3',[(957,1003),(947,998)]+seg('taa9a3',(937,1000),(1030,1370))[:-1][:]+[b])],
 [],[('SKIP',loop(ISL))],[wall('tcf989',ISL[0]),wall('tcd4ba',ISL[1])],
 [[[c]+seg('t7d0c6',(1101,1052),(1113,1027))+[(1113,1024)],[(1127,1024)]+seg('t24919',(1127,1029),(1105,1066))+[e]],
  [[b]+seg('taa9a3',(1030,1370),(1049,1348))+[(1049,1344)],[(1063,1344)]+seg('t25f6c',(1063,1345),(1028,1382))+[a]]])

a=(1279,1177);b=(1387,736);c=(1374,736);e=(1280,1191)
ring=lambda k,*x:(k,W[k]+list(x))
group('east-caves','East Caves',[
 ('tc922d',seg('tc922d',a,(1378,717))+[b]),
 ('tdc08b',[c]+seg('tdc08b',(1374,735),(1309,684))+[(1304,688)]),
 ('tccd1b',seg('tccd1b')[::-1]),
 ('t3ee50',[(1320,998)]+seg('t3ee50')),
 ('te002e',[(1318,1072)]+seg('te002e')[::-1]+[e])],[],
 [ring('tf62e0'),ring('t54830'),ring('t2a82c'),ring('t3b478'),ring('t13588'),ring('t798ee'),ring('tf85be'),
  ring('tf9817',(1289,942)),('t1da0c',[(1282,988),(1284,984),(1289,984),(1291,986),(1290,989),(1286,990)]),ring('t15428',(1336,941)),
  (None,[(1338,870),(1342,870),(1344,873),(1342,877),(1338,876),(1337,873)])],
 [path('ledge-t47cac','rm-s-wall','walls',d([(1244,780),(1242,790),(1245,797),(1245,810),(1248,813),(1254,813),(1258,816),(1265,808),(1269,804)]),' data-trace="cavern"')],
 [[[b]+seg('tc922d',(1388,744),(1408,793)),seg('tdc08b')[::-1][:seg('tdc08b')[::-1].index((1379,745))+1]+[c]],
  [[a]+seg('tc922d',(1272,1179),(1255,1152)),[(1242,1152)]+seg('taf1f3')[::-1]+[e]]])
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(G)+'\n</svg>'))
