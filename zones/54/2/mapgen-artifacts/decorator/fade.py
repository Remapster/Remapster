"""Rebuild water.sea and the two southern coasts from the placed decor; argv[1] = variant."""
import re,sys
t=open('decor.svg').read()
def D(i): return re.search(r'id="%s"[^>]* d="([^"]+)"'%re.escape(i),t).group(1)
sw,s,sea=D('coast.south-west'),D('coast.south'),D('water.sea')
swp=sw[1:].split(' L'); sp=s[1:].split(' L')
swk=swp[:swp.index('426,1386')+1]; sk=sp[:sp.index('938,1556')+1]
E_,W_={'C':(['960,1620','1010,1710','1090,1820','1180,1930','1290,2048'],['398,1430','352,1500','300,1600','250,1730','210,1880','180,2048']),
 'D':(['950,1590','990,1650','1070,1720','1190,1790','1340,1860','1520,1930','1720,2048'],['396,1416','340,1470','270,1540','190,1640','110,1770','40,1900','0,1980'])}[sys.argv[1]]
a=sea.index('L960,1482'); b=sea.index(' Z',a)
n=sea[:a]+'L'+' L'.join(sk+E_)+sea[b:]
w=n.index('M0,2048'); c=n.index('L704,1078',w)
start='M' if W_[-1].startswith('0,') else 'M0,2048 L'
n=n[:w]+start+' L'.join((swk+W_)[::-1])+n[c+len('L704,1078'):]
for o,x in((sea,n),(sw,'M'+' L'.join(swk)),(s,'M'+' L'.join(sk))):
    assert t.count(o)==1; t=t.replace(o,x)
open('out/decor.svg','w').write(t)
