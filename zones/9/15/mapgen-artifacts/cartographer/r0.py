import re
p='out/drawing.svg';s=open(p).read()
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s".*\n'%i,'',s);assert n==1,i
def setd(i,d,extra=''):
    global s
    s,n=re.subn(r'(id="%s"[^>]*?) d="[^"]*"'%i,lambda m:m.group(1)+extra+' d="'+d+'"',s);assert n==1,i
for i in 'floor-10 ledge-tb4cc1 ledge-tbf722 ledge-te3549 ledge-t66a69 ledge-1 ledge-2 ledge-ta9c7f ledge-t0d612 ledge-t7ea3e ledge-t4c8bd'.split(): rm(i)
P=' data-pit="1"'
setd('ledge-t88083','M902,838 L967,838 L967,869 L986,869 L1006,876 L1006,928 L979,928 L979,955 L933,955 L933,942 L902,942 L902,904 L942,904 A20,20 0 1 0 942,887 L918,887 L918,851 L902,851 Z',P)
setd('ledge-t58db3','M1146,838 L1081,838 L1081,869 L1062,869 L1042,876 L1042,928 L1069,928 L1069,955 L1115,955 L1115,942 L1146,942 L1146,904 L1106,904 A20,20 0 1 1 1106,887 L1130,887 L1130,851 L1146,851 Z',P)
setd('ledge-te8450','M933,991 L979,991 L979,1017 L1069,1017 L1069,991 L1115,991 L1115,1050 L933,1050 Z',P)
setd('wall-t84e9d','M967,838 L979,838'); setd('wall-3','M1069,838 L1081,838')
setd('wall-t6a7d1','M902,877 L902,904'); setd('wall-t8e403','M1146,877 L1146,904')
s=s.replace('<path id="wall-4"','<path id="wall-6" class="rm-s-wall_built" data-layer="walls" d="M902,942 L902,1082"/>\n<path id="wall-7" class="rm-s-wall_built" data-layer="walls" d="M1146,942 L1146,1082"/>\n<path id="wall-4"')
setd('floor-4','M845,979 L896,979 L896,1005 L845,1005 Z')
setd('floor-6','M1216,979 L1154,979 L1154,1005 L1216,1005 Z')
# embedded copy of the tokens
s=s.replace('stroke:#432206;stroke-width:4;','stroke:#432206;stroke-width:3;').replace('.rm-f-floor_field{fill:#f0d396}','.rm-f-floor_field{fill:#eac883}')
open(p,'w').write(s)
