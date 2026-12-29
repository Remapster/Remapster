import re
p='out/drawing.svg'; s=open(p).read()
new='<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="M1036,858 L1042,862 L1046,866 L1051,866 L1055,863 L1062,860 L1066,858"/>\n  <path id="ledge-2" class="rm-s-wall" data-layer="walls" d="M1040,870 L1047,872 L1051,874 L1055,872"/>'
s,n=re.subn(r'<path id="ledge-1"[^>]*/>(\s*<path id="ledge-2"[^>]*/>)?',new,s); assert n==1
open(p,'w').write(s)
