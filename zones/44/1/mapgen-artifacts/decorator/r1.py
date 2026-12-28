import re
D=open('drawing.svg').read(); W={}
for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"[^>]*>',D):
    W[m[1]]=[tuple(map(int,p)) for p in re.findall(r'(-?\d+),(-?\d+)',m[2])]
g=lambda n:W['wall-%d'%n]
d=lambda p:'M'+' L'.join('%d,%d'%q for q in p)+' Z'
north=[(1118,728),(1142,700),(1144,668),(1116,646),(1070,638),(976,638),(930,646),(902,668),(904,700),(928,728)]
west=[(632,1124),(606,1106),(584,1112),(570,1144),(570,1216),(584,1248),(606,1256),(632,1236)]
bay=g(105)+west+g(106)+g(107)+g(108)+g(109)+north
new={'water.bay':d(bay)+' '+' '.join(d(g(n)) for n in range(112,121)),'water.southwest-bay':d(g(110)),'water.southeast-bay':d(g(111))}
S=open('out/decor.svg').read()
for i,v in new.items(): S,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%re.escape(i),lambda m:m[1]+v,S); assert n==1
def use(i,size,anc,x,y,k,mir):
    global S
    a='x="%.1f" y="%.1f" width="%.1f" height="%.1f"'%(x-anc[0]*k,y-anc[1]*k,size[0]*k,size[1]*k)
    if mir: a+=' transform="translate(%d 0) scale(-1 1)"'%(2*x)
    S,n=re.subn(r'(<use id="%s"[^>]*?) x="[^/]*/>'%re.escape(i),lambda m:m[1]+' '+a+'/>',S); assert n==1
use('mountain.main',(120,80),(60,78),1008,1110,1,0)
use('mountain.east',(120,80),(60,78),1113,1114,.75,1)
use('hill.west',(36,34),(18,32),938,1098,1.05,0)
use('palm.10',(48,52),(24,50),833,1292,.865,1)
open('out/decor.svg','w').write(S)
S=open('out/decor.svg').read()
use('palm.18',(48,52),(24,50),1176,1236,.86,1)
use('palm.25',(48,52),(24,50),1215,1370,.91,0)
open('out/decor.svg','w').write(S)
