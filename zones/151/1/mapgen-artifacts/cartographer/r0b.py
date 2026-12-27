import re
p='out/drawing.svg'; s=open(p).read()
s=re.sub(r'<path id="wall-1[23]" .*?/>\n','',s)
def r(i,a,b):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*? d="[^"]*?)%s'%(i,re.escape(a)),lambda m:m[1]+b,s); assert n==1,i
r('wall-t28eff','L1178,1043 L1178,1008','L1180,1043')
r('wall-1','M1178,1008','M1178,1043 L1178,1008')
r('wall-t60f8a','M1190,1008 L1190,1043 L1194','M1188,1043 L1194')
r('wall-t57526','L1190,1008','L1190,1008 L1190,1043')
open(p,'w').write(s)
