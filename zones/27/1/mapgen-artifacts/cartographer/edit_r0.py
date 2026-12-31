import re,json
p='out/drawing.svg'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
rep(' data-pit="1"','')
# F001
rep('L781,762 L765,778 L755,757','L781,757 L777,769 L769,777 L755,757')
rep('L755,757 L765,778"','L755,757 L769,777"')
rep('L781,627 L781,762"','L781,627 L781,757 L777,769"')
setd('ledge-1','M769,777 L777,769')
setd('wall-t7ddd5','M769,777 L771,779 L755,795 L755,869 L795,909 L869,909 L876,902')
setd('wall-tb95c8','M777,769 L779,771 L795,755 L869,755 L909,795 L909,869 L902,876')
for i in('wall-3','wall-4'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1
# channel
setd('floor-4','M769,777 L771,779 L755,795 L755,869 L795,909 L869,909 L876,902 L878,893 L893,878 L902,876 L909,869 L909,795 L869,755 L795,755 L779,771 L777,769 Z')
setd('floor-5',' '.join([
 'M876,902 L883,902 L883,1037 L1011,1037 L1011,1139 L820,1139 L820,1146 L1018,1146 L1018,1030 L890,1030 L890,900 L884,893 L878,893 Z',
 'M902,876 L900,881 L909,892 L909,1011 L1011,1011 L1011,948 L1018,948 L1018,1018 L902,1018 L902,895 L893,884 L893,878 Z',
 'M1037,948 L1037,1139 L1165,1139 L1165,1267 L1248,1267 L1248,1293 L1139,1293 L1139,1165 L909,1165 L909,1293 L902,1293 L902,1158 L1146,1158 L1146,1286 L1208,1286 L1208,1274 L1158,1274 L1158,1146 L1030,1146 L1030,948 Z',
 'M820,1165 L883,1165 L883,1293 L890,1293 L890,1158 L820,1158 Z']))
l='<path id="ledge-6"'; k=s.index('\n',s.index(l))+1
s=s[:k]+'''<path id="ledge-7" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="M878,893 L893,878"/>
<path id="ledge-8" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="M1208,1274 L1208,1286"/>
'''+s[k:]
open(p,'w').write(s)
