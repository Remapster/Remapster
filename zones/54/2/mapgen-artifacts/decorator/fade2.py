"""r1, from scratch/r0-decor.svg: end the northern coasts, split coast.south-west and the western sea."""
import re
t=open('scratch/r0-decor.svg').read()
el=lambda i: re.search(r'<path id="%s"[^>]*/>\n'%re.escape(i),t).group(0)
def D(i): return re.search(r' d="([^"]+)"',el(i)).group(1)
P=lambda i: D(i)[1:].split(' L')
J=' L'.join
nw,ne,sw,sea=P('coast.north-west'),P('coast.north-east'),P('coast.south-west'),D('water.sea')
nwk=nw[:nw.index('742,560')+1]
nek=ne[:ne.index('1384,622')+1]+['1412,598']
iw=sw.index('652,1086')
reef=sw[:iw+1]+['634,1078']                      # west of the reef
q=sw.index('326,996'); z=sw.index('395,1304')
north=['400,989']+sw[sw.index('384,988'):q+1]; cove=sw[q:z+1]; tail=sw[z:]   # 54/3: only the ends touch the open sea edge
rings=['M'+r.strip() for r in sea.split('M')[1:]]
# east: the unlined edge leaves the coast end and bends away
E=['1460,612','1530,632','1620,640','1740,668','1880,680','2048,712']
r=rings[0]; assert r.startswith('M2048,2048 L2048,438')
a=r.index('L1216,842'); rings[0]='M2048,2048 L'+J((nek+E)[::-1])+' '+r[r.index('L1208,845'):]
k=[i for i,x in enumerate(rings) if '704,1078' in x][0]; w=rings[k]
i0=w.index('L704,1078')+len('L704,1078'); i1=w.index('L918,608')
reefshore=w[i0:i1].strip()
G=['664,606','618,680','596,770','606,860','632,950','630,1020']
inner='M'+J(reef[::-1])+' '+reefshore+' L'+J(nwk)+' L'+J(G)+' Z'
south=w[:w.index('L384,988')]                     # map edge, south-west fade, cove, headland
H=['384,988','400,989','402,940','400,880','384,832','336,790','250,764','130,752','0,756']
outer=south+'L'+J(H)+' Z'
rings[k:k+1]=[inner,outer]
def put(i,d,*new):
    global t
    o=el(i); n=o.replace(D(i),d)+''.join(o.replace(D(i),y).replace(i,x) for x,y in new)
    t=t.replace(o,n)
put('coast.north-west','M'+J(nwk)); put('coast.north-east','M'+J(nek))
put('coast.south-west','M'+J(cove),('coast.headland','M'+J(north)),('coast.south-point','M'+J(tail)),('coast.reef-west','M'+J(reef)))
put('water.sea',' '.join(rings))
open('out/decor.svg','w').write(t)
