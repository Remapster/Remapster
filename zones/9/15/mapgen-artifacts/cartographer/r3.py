import re
p='out/drawing.svg';s=open(p).read()
def setd(i,d):
    global s
    s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%i,lambda m:m.group(1)+d,s); assert n==1,i
setd('floor-10','M902,838 L1146,838 L1146,1037 L1115,1037 L1115,1050 L933,1050 L933,1037 L902,1037 Z')
s0=s
s=s.replace('L1146,942 L1146,1082 L1115,1082 L1115,991 L1069,991 L1069,1017 L979,1017 L979,991 L933,991 L933,1082 L902,1082 L902,942','L1146,942 L1146,1082 L902,1082 L902,942').replace(' L933,955 L979,955 L979,928 L1006,928 L1006,876 L986,869 L967,869 Z',' L933,955 L979,955 L979,928 L1006,928 L1006,876 L986,869 L967,869 Z M933,991 L933,1050 L1115,1050 L1115,991 L1069,991 L1069,1017 L979,1017 L979,991 Z')
assert s!=s0
s=re.sub(r'(<path id="floor-13" )',r'\1fill-rule="evenodd" ',s)
setd('floor-14','M974,1082 L1010,1082 L1010,1112 L974,1112 Z')
setd('floor-15','M1039,1082 L1075,1082 L1075,1112 L1039,1112 Z')
setd('ledge-te8450','M1115,1050 L933,1050 L933,991 L979,991')
setd('ledge-t4c8bd','M1115,1050 L1115,991 L1069,991')
setd('wall-t5a8ce','M902,1082 L974,1082')
k=s.index('</g>',s.index('id="hall"'))
W='<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>\n'
s=s[:k]+W%('wall-4','M1010,1082 L1039,1082')+W%('wall-5','M1075,1082 L1146,1082')+s[k:]
open(p,'w').write(s)
