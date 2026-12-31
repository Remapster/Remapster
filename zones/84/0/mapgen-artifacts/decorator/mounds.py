import re,json
s=open('out/decor.svg').read()
R=[("z2xa",914,835,"north-west",892,830),("z2xc",1138,840,"north-east",1160,835),("z2x8",722,680,"north-east",744,675),("z2xm",545,828,"south-east",566,835),("z2xg",895,1020,"south-west",874,1027),("z2xe",990,955,"north-east",1012,950),("z2xi",1204,1262,"south-east",1225,1269),("f7",797,834,"south-west",776,841),("g8",925,920,"north-west",903,915),("h6",1078,730,"south-east",1099,737),("h8-east",1056,990,"south-east",1077,997),("h8-west",1024,1022,"south-west",1003,1029),("e8",670,995,"south-west",649,1002),("j8",1250,985,"north-east",1272,980),("i9",1152,1122,"south-east",1173,1129)]
st=json.load(open('style/stencils.json'));st=st.get('stencils',st)
def foot(i):
    m=re.search(r'<use id="%s"[^>]*/>'%re.escape(i),s);t=m[0]
    h=re.search('href="#rm-([^"]+)"',t)[1];g=lambda k:float(re.search(' %s="([^"]+)"'%k,t)[1])
    a=st[h]['anchor_px'];return h,round(g('x')+a[0],1),round(g('y')+a[1],1),(g('width'),g('height'))==tuple(st[h]['size_px']),m.start()
for n,hx,hy,d,dx,dy in R:
    H=foot(f'mound.{n}.hill');D=foot(f'mound.{n}.door')
    ok=H[1:4]==(hx,hy,True) and D[0]=='burrow-door-'+d and D[1:4]==(dx,dy,True) and ((D[4]<H[4])==(d[:5]=='north'))
    print(n,'ok' if ok else ('BAD',H,D))
print(len(re.findall('id="mound',s)))
o=open('original.json').read(); print(o[:1500])
j=json.loads(o); print(j.keys())
print([x for x in re.findall(r'\{[^{}]*tree\.[137]"[^{}]*\}',o)][:6])
