import re
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
def sub(s,i,old,new):
    m=re.search(r'<path id="%s"[^>]*>'%i,s); t=m.group(0)
    assert t.count(old)==1,(i,t.count(old))
    return s[:m.start()]+t.replace(old,new)+s[m.end():]
w=re.search(r'id="wall-t3841e"[^>]* d="M(1264,1598 .*?) L1327,1592',s).group(1)
f=re.search(r'L1306,1573 (L1301,1585 .*?L1324,1594) L1327,1592',re.search(r'<path id="floor-4"[^>]*>',s).group(0)).group(1)
print(w);print(f)
s=sub(s,'wall-t3841e',w,'1306,1573 L1313,1582 L1320,1588')
s=sub(s,'floor-4',f,'L1313,1582 L1320,1588')
open(p,'w',encoding='utf-8',newline='').write(s)
