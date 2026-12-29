import re,json
p='out/drawing.svg';s=open(p).read()
def get(i):
    m=re.search(r'<path id="%s"[^>]*? d="([^"]*)"'%re.escape(i),s);return m.group(1),m.start(1),m.end(1)
def put(i,d):
    global s
    _,a,b=get(i);s=s[:a]+d+s[b:]
def S(q):return ' L'.join(f'{x},{y}' for x,y in q)
def rep(i,old,new):
    d=get(i)[0]
    for o,n in((old,new),(old[::-1],new[::-1])):
        # a closed ring may start inside the run
        for sub in d.split(' M'):
            closed=sub.rstrip().endswith('Z'); pts=[tuple(map(int,q)) for q in re.findall(r'(-?\d+),(-?\d+)',sub)]
            n_=len(pts)
            for r in range(n_ if closed else 1):
                t=pts[r:]+pts[:r]
                for k in range(n_-len(o)+1):
                    if t[k:k+len(o)]==o:
                        t=t[:k]+n+t[k+len(o):]
                        new_='M'+S(t)+(' Z' if closed else '')
                        orig=sub if sub.startswith('M') else 'M'+sub
                        full=d if d.startswith(sub) else None
                        dd=d.replace(sub,new_ if sub.startswith('M') else new_[1:],1)
                        put(i,dd);return
    raise SystemExit(('not found',i,old))
off=lambda q,dx,dy:[(x+dx,y+dy) for x,y in q]
sh1=dict(a=[(758,1001)],out=[(762,1003),(761,1010),(757,1011),(752,1009)],b=[(751,1006)],inn=[(756,1006)])
sh2=dict(a=[(626,1135)],out=[(624,1136),(620,1139),(620,1143),(623,1146),(628,1147),(631,1144)],b=[(632,1142)],inn=[(626,1141)])
sh3=dict(a=[(969,1161)],out=[(971,1157),(977,1158),(979,1162),(977,1168)],b=[(974,1169)],inn=[(974,1162)])
sh5=dict(a=[(1360,1297)],out=[(1358,1292),(1353,1292),(1350,1296),(1350,1303)],b=[(1354,1304)],inn=[(1355,1298)])
mv=lambda h,dx,dy:{k:off(v,dx,dy) for k,v in h.items()}
J=[('wall-1',[(762,1003),(761,1010),(758,1011),(752,1007)],sh1),
('wall-1',[(625,1136),(621,1142),(623,1146),(628,1146)],sh2),
('wall-20',[(972,1158),(977,1158),(979,1162),(977,1168)],sh3),
('wall-7',[(1111,1452),(1114,1453),(1114,1456),(1110,1459),(1107,1458),(1104,1455)],mv(sh1,352,448)),
('wall-10',[(1360,1297),(1354,1293),(1350,1296),(1350,1301)],sh5),
('wall-10',[(1457,1264),(1454,1267),(1453,1270),(1456,1274),(1461,1274)],mv(sh2,832,128))]
pits=[]
for w,old,h in J:
    rep(w,old,h['a']+h['out']+h['b']); rep('floor-1',old,h['a']+h['inn']+h['b'])
    pits.append(f'<path id="PIT" class="rm-s-wall" data-layer="walls" data-pit="1" d="M{S(h["a"]+h["out"]+h["b"]+h["inn"])} Z"/>')
n=max(int(x) for x in re.findall(r'id="wall-(\d+)"',s)); ids=[]
for k,t in enumerate(pits): ids.append(f'wall-{n+1+k}');pits[k]=t.replace('PIT',ids[-1])
i=s.index('</g>',s.index('<g id="jungle"'));s=s[:i]+'\n'.join(pits)+'\n'+s[i:]
# F003
put('wall-38','M1238,1117 L1238,1113 L1254,1113 L1254,1139 L1247,1139'); put('wall-40','M1238,1139 L1247,1139 L1247,1130 L1238,1130')
s=re.sub(r'<path id="wall-41"[^>]*/>\n?','',s)
d=get('floor-18')[0];print(d[d.index('Z'):]); d=d.replace('1247,1137','1247,1139').replace(' L1238,1139 L1238,1137','').replace(' L1238,1137 L1238,1139','').replace(' L1238,1137','');print(d[d.index('Z'):]);put('floor-18',d)
put('wall-t99bfd.1','M1271,1397 L1271,1388')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='dead-ends': e['text']="The ways to (758, 1006), (626, 1142), (974, 1163), (1110, 1455), (1354, 1298) and (1458, 1270) end in two small open shafts each, about 17 yalms down, with no floor in the data below. Each pair is one pit outline (data-pit) on the end wall (F001)."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"Each of the six ends now has one closed outline with data-pit round its two holes. Its outer side lies on the end wall, the floor is cut out there, and the way in front stays free. The end walls moved out by 1 to 3 px to take in the whole holes.","changed":ids+["wall-1","wall-7","wall-10","wall-20","floor-1"]},
{"id":"F003","reply":"fixed","text":"One line for both: the chamber's south side is now at y 1139, wall-38 ends on it at (1247, 1139), and wall-41 is gone. The chamber stays open to the west.","changed":["wall-38","wall-40","wall-41","floor-18"]},
{"id":"F004","reply":"fixed","text":"The line now ends straight at (1271, 1388), level with the west side.","changed":["wall-t99bfd.1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Yhoator Jungle, cartographer, r0\n\nThere were no remarks and no findings.","# Yhoator Jungle, cartographer, r1\n\nThere were no remarks. In r1 there were three findings, all done:\n- F001: the shafts at the six dead ends are drawn as pits.\n- F003: the two walls beside a chamber of the eastern temple are one line.\n- F004: the hook at the entrance of the south-eastern temple is gone.")
r=r.replace("- Six tunnels end in dark holes. I closed them; they may be shafts.","- The shafts at the six dead ends (F001) are drawn as pits, as the data has no floor below. If they lead to another zone, they are holes.")
open('out/report.md','w').write(r)
