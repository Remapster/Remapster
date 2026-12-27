import re
P='out/drawing.svg'; s=open(P).read()
def sub(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a,c); s=s.replace(a,b)
def inpath(i,a,b):
    global s
    m=re.search(r'<path id="%s"[^>]*>'%re.escape(i),s); t=m[0]; assert t.count(a)==1,(i,a,t.count(a)); s=s.replace(t,t.replace(a,b))
def after(i,new):
    global s
    m=re.search(r'<path id="%s"[^>]*>'%re.escape(i),s); s=s.replace(m[0],m[0]+'\n'+new)
def wall(i,d,x=''): return f'<path id="{i}" class="rm-s-wall" data-layer="walls"{x} d="{d}"/>'
pit=' data-pit="1"'
# west
def d(i): return re.search(r'<path id="%s"[^>]* d="([^"]+)"'%re.escape(i),s)[1]
def cut(i,a,b):
    """cut line i between the point runs a (end of first) and b (start of second)"""
    x=d(i); k=x.index(a)+len(a); j=x.index(b); return x[:k],'M'+x[j:]
floor_edits=[]
x=d('wall-tbdc30'); assert '592,986 L599,992 L623,1003 L626,1003' in x
h,t=x.split('592,986 L599,992 L623,1003 ')
inpath('wall-tbdc30',x,h+'592,986 L595,992')
after('wall-tbdc30',wall('wall-tbdc30.1','M623,1003 '+t))
after('wall-tbdc30.1',wall('pit-west','M595,992 L599,992 L611,998 L623,1003 L625,1008 L617,1007 L611,1009 L604,1011 L597,1010 L591,1004 L591,997 Z',pit))
# south
x=d('wall-te9b2d'); assert x.endswith('Z') and '973,1236 L976,1238 L991,1243 L1003,1249 L1009,1256' in x
h,t=x[:-2].split(' L991,1243 L1003,1249 ')
inpath('wall-te9b2d',x,'M1003,1249 '+t+' L'+h[1:])
after('wall-te9b2d',wall('pit-south','M976,1238 L991,1243 L1003,1249 L1007,1246 L1009,1240 L1008,1234 L1003,1230 L997,1229 L990,1231 L985,1234 L976,1232 Z',pit))
# east
x=d('wall-tfa796'); h,t=x.split('L1574,1118 L1567,1130 ')
inpath('wall-tfa796',x,h+'L1579,1104')
after('wall-tfa796',wall('wall-tfa796.1','M1567,1130 '+t))
after('wall-tfa796.1',wall('pit-east','M1579,1104 L1574,1118 L1567,1130 L1569,1134 L1574,1137 L1580,1137 L1586,1132 L1588,1125 L1586,1118 L1583,1112 L1584,1104 Z',pit))
# north
inpath('wall-t87a67','M1132,717 L1125,734 L1119,746','M1119,746')
inpath('wall-te54bb','1132,717','1132,717 L1131,720')
after('wall-t87a67',wall('pit-north','M1131,720 L1125,734 L1119,746 L1121,750 L1126,753 L1132,753 L1138,748 L1140,741 L1138,734 L1135,728 L1136,720 Z',pit))
# floors follow
def ins(a,b,p):
    global s
    n=0
    for m in list(re.finditer(r'<path id="floor-[^>]*>',s)):
        t=m[0]
        for u,v in((a,b),(b,a)):
            q=f'{u} L{v}'
            if q in t: s=s.replace(t,t.replace(q,f'{u} L{p} L{v}')); n+=1;print(p,re.search('id="([^"]+)',t)[1]); break
    assert n==1,(a,b,n)
ins('592,986','599,992','595,992'); ins('599,992','623,1003','611,998')
ins('1580,1101','1574,1118','1579,1104')
ins('1125,734','1132,717','1131,720')
# F006
inpath('wall-t598f6','1193,1322 L1213','1193,1322 L1202,1321 L1213')
after('floor-23','<path id="floor-34" class="rm-f-floor_field" data-layer="floor-L0" d="M1183,1307 L1177,1316 L1193,1322 L1202,1321 L1190,1313 Z"/>')
# styles of today
tok=open('style/tokens.css').read()
used=sorted(set(re.findall(r'class="([^"]+)"',s)))
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+'\n'.join(l for l in tok.splitlines() if any(l.startswith('.'+c+'{') for c in used))+'\n'+m[2],s,flags=re.S)
open(P,'w').write(s)
