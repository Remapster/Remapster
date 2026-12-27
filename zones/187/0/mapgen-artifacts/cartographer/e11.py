import re
p='out/drawing.svg'; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%re.escape(i),'',s); assert n==1,i
for i in ['wall-t118cc.1','wall-t8a6d4.1','floor-20','wall-102','wall-te2de4.1','floor-22','wall-tbc5ee.1','wall-16','floor-3','wall-2','wall-3','wall-104']: drop(i)
sub('L404,812 L384,818 L368,819 L368,849 L396,848 L408,841 L420,839','L404,812 L408,841 L420,839')
sub('L1328,1775 L1331,1790 L1331,1813 L1359,1813 L1357,1774 L1355,1768','L1328,1775 L1355,1768')
sub('L283,1700 L283,1676 L192,1676 L192,1652 L283,1652 Z','L283,1700 Z')
sub('M192,1652 L283,1652 L283,1628','M283,1628')
sub('L283,1700 L283,1676 L192,1676 Z','L283,1700 Z')
sub('<g id="canal-passage" data-name="Passage to Toraimarai Canal">\n</g>\n','')
sub('<path id="ledge-t25705"','<path id="wall-105" data-layer="walls" class="rm-s-wall" d="M1026,389 L1043,407"/>\n<path id="ledge-t25705"')
open(p,'w',encoding='utf-8',newline='\n').write(s)
