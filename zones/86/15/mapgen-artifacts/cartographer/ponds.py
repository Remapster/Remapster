import re,json
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
D=lambda ps:'M'+' L'.join('%d,%d'%p for p in ps)
t=open('out/drawing.svg').read()
get=lambda i:P(re.search(r'id="%s"[^>]* d="M([^"]*?)( Z)?"'%re.escape(i),t)[1].replace('L',''))
def put(i,d):
    global t
    t,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%re.escape(i),lambda m:m[1]+d,t); assert n==1,i
# points where a shore meets a wall, inside a wall segment: (wall, before, new)
INS=[('wall-te448c',(1002,843),(1005,848)),('wall-tf57b9',(998,862),(996,859)),('wall-te4016',(1009,866),(1004,864)),
('wall-te205a',(1291,914),(1301,923)),('wall-t244df',(1322,966),(1326,973)),('wall-t244df.2',(1322,989),(1319,987)),
('wall-ta8fec',(927,1134),(931,1127)),('wall-ta8fec',(932,1125),(937,1116))]
ring=get('floor-1')
def ins(ps,a,new,nxt):
    i,j=ps.index(a),ps.index(nxt); assert abs(i-j)==1,(a,nxt); ps.insert(max(i,j),new)
for w,a,new in INS:
    ps=get(w); nxt=ps[ps.index(a)+1]; ins(ps,a,new,nxt); put(w,D(ps)); ins(ring,a,new,nxt)
# shores, each in the order the floor's ring (clockwise) goes along it for the piece named
S={
'nw':P('1005,848 1001,850 998,854 996,859'),
'nw2':P('1004,864 1005,861 1007,857 1008,852'),
'sw':P('931,1127 934,1131 937,1136 938,1142'),
'sw2':P('949,1138 950,1132 949,1126 947,1121 944,1119 941,1118 937,1116'),
'ne':P('1301,923 1297,925 1294,927 1292,930 1291,934 1291,940 1290,947'),
'ne2':P('1302,950 1303,944 1306,939 1309,934'),
'e':P('1326,973 1322,976 1317,978 1312,981'),
'e2':P('1319,987 1323,986 1327,983 1329,979'),
}
ix=ring.index
def arc(a,b):
    i,j=ix(a),ix(b); return ring[i:j+1] if i<=j else ring[i:]+ring[:j+1]
def shore(k): return S[k][1:-1]
main=arc(S['nw2'][-1],S['ne'][0])+shore('ne')+arc(S['ne'][-1],S['sw2'][0])+shore('sw2')+arc(S['sw2'][-1],S['nw2'][0])+shore('nw2')
mid=arc(S['ne2'][-1],S['e'][0])+shore('e')+arc(S['e'][-1],S['ne2'][0])+shore('ne2')
east=arc(S['e2'][-1],S['e2'][0])+shore('e2')
north=arc(S['nw'][-1],S['nw'][0])+shore('nw')
west=arc(S['sw'][-1],S['sw'][0])+shore('sw')
A=P('982,967 985,965 990,964 995,963 1000,963 1004,965 1007,968 1009,972 1009,976 1007,980 1004,984 1001,986 998,987 996,985 995,982 995,979 994,977 992,975 990,975 988,977 987,980 985,980 982,978 981,975 980,972 980,969')
B=P('1006,995 1009,994 1013,994 1017,995 1020,998 1021,1002 1020,1006 1017,1009 1013,1010 1010,1008 1007,1004 1005,1001 1004,998')
area=lambda ps:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ps,ps[1:]+ps[:1]))/2
assert area(main)>0 and area(A)>0 and area(B)>0
put('floor-1',D(main)+' Z '+D(A[::-1])+' Z '+D(B[::-1])+' Z')
new=''.join('<path id="%s" class="rm-f-floor_field" data-layer="floor-L0" d="%s Z"/>\n'%(i,D(p)) for i,p in
 [('floor-6',north),('floor-7',mid),('floor-8',east),('floor-9',west)])
t=t.replace('<path id="floor-2"',new+'<path id="floor-2"',1)
open('out/drawing.svg','w').write(t)
def pond(u,v): # water ring between the two shores, walls between them from the old ring
    return S[u]+arc(S[u][-1],S[v][0])[1:]+S[v][1:]+arc(S[v][-1],S[u][0])[1:-1]
R={}
R['pond-cavern-north']=A;R['pond-cavern-south']=B
# walk: shore of one piece reversed, along the wall, other shore reversed, along the other wall
def strip(x,y):
    X,Y=S[x][::-1],S[y][::-1]
    return X+arc(X[-1],Y[0])[1:-1]+Y+arc(Y[-1],X[0])[1:-1]
R['pond-north-tunnel']=strip('nw','nw2');R['pond-southwest-tunnel']=strip('sw2','sw')
R['pond-east-tunnel']=strip('ne','ne2');R['pond-far-east-tunnel']=strip('e','e2')
for k,v in R.items(): print(k,abs(area(v))/2.56,'yalm2',' '.join('(%d,%d)'%p for p in v))
json.dump(R,open('scratch/ponds.json','w'))
print({n:round(area(p)/2.56) for n,p in zip(('main','mid','east','north','west'),(main,mid,east,north,west))})
