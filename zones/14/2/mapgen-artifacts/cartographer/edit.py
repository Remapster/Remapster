import re
p='out/drawing.svg'; s=open(p).read()
mir=lambda P:[(x,2048-y) for x,y in P]
D=lambda P:'L'.join('%d,%d '%q for q in P).strip()
def rep(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
half=[(899,943),(906,943),(914,945),(923,949),(930,954)]
inn=[(907,949),(911,955)]
m=lambda P:[(x,1920-y) for x,y in P]           # about the device's own axis, y 960
N=half+[(935,960)]+m(half)[::-1]+m(inn)+inn[::-1]
S=mir(N)
rep('M910,970 L925,970 L933,966 L936,960 L933,954 L925,950 L910,950 L912,960 Z','M'+D(N)+' Z',2)
rep('M910,1078 L925,1078 L933,1082 L936,1088 L933,1094 L925,1098 L910,1098 L912,1088 Z','M'+D(S)+' Z',2)
R=[(989,957),(996,946),(1004,947),(1020,953),(1037,963),(1034,967),(1018,968),(1010,973),(1008,986)]
Q=mir(R)
i=s.index('<path id="floor-1"'); j=s.index('/>',i); f=s[i:j]
a='L989,957 L995,973 L996,985 L1008,986'; assert a in f
f=f.replace(a,'L'+D(R))
a='M996,1063 L995,1075 L989,1091'; assert a in f
f=f.replace(a,'M'+D(Q[::-1]))
a=' L1016,1055 L1008,1062 Z'; assert a in f
f=f.replace(a,' L1016,1055 Z')
s=s[:i]+f+s[j:]
new='<g id="side-spaces" data-name="Side spaces by the landing">\n'+''.join('<path id="wall-side-%s" class="rm-s-wall" data-layer="walls" d="M%s"/>\n'%(n,D(P)) for n,P in(('north',R),('south',Q)))+'</g>\n'
s=s.replace('<g id="corridor"',new+'<g id="corridor"').replace('  ',' ')
s=re.sub(r'(\d)L',r'\1 L',s)
open(p,'w').write(s)
