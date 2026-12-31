import re
p='out/drawing.svg'; t=open(p).read()
def sub(i,a,b):
    global t
    m=re.search(r'<path id="%s"[^>]*>'%i,t); s=m.group(0); assert s.count(a)==1,(i,a)
    t=t.replace(s,s.replace(a,b))
sub('floor-19','L404,812 L384,818 L368,819 L368,849 L396,848 L408,841 L420,839','L404,812 L400,813 L410,841 L420,839')
sub('wall-t118cc',' L384,818 L368,819',' L400,813')
sub('wall-t8a6d4','M368,849 L396,848 L408,841 L420','M410,841 L420')
sub('floor-21','L1331,1790 L1331,1813 L1359,1813 L1357,1774 L1346','L1354,1766 L1346')
sub('wall-15',' L1331,1790 L1331,1813','')
sub('wall-te2de4','M1359,1813 L1357,1774','M1354,1766')
sub('floor-23',' L283,1676 L192,1676 L192,1652 L283,1652 Z',' Z')
sub('floor-24','M192,1652 L283,1652 L283,1628','M283,1628'); sub('floor-24',' L283,1676 L192,1676 Z',' Z')
sub('wall-tbc5ee','M192,1652 L283,1652 L283,1628','M283,1628 L283,1700')
for i in('floor-20','floor-22','wall-16'):
    t,n=re.subn(r'<path id="%s"[^>]*>\n?'%i,'',t); assert n==1
t,n=re.subn(r'<g id="canal-passage".*?</g>\n?','',t,flags=re.S); assert n==1
open(p,'w').write(t)
