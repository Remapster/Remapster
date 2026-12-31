import re
p='out/decor.svg'; s=open(p).read()
a='d="M765,756 L790,754 L808,754'; b='L808,746 L790,746 L765,749 L750,748 L749,748 L747,749 L747,751 L747,752 L748,754 L750,754 Z"'
assert s.count(a)==1 and s.count(b)==1
# 8 px wide, middle y 757 through the gate (x 763 to 774), back on its line at x 794
s=s.replace(a,'d="M763,761 L774,761 L784,758 L794,754 L808,754')
s=s.replace(b,'L808,746 L794,746 L784,750 L774,753 L763,753 L749,753 L747,754 L747,756 L747,758 L748,760 L750,761 Z"')
s,n=re.subn(r'<use id="banner"[^>]*/>\n','',s); assert n==1
open(p,'w').write(s)
