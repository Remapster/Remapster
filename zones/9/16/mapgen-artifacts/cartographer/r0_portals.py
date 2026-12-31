import re
p='out/drawing.svg'; s=open(p).read()
def sub(i,new):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>'%i,lambda m:'\n'.join(new),s); assert n==1,i
W='<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'
F='<path id="%s" class="rm-f-floor_built" data-layer="%s"%s d="%s"/>'
sub('floor-1',[
 F%('floor-1','floor-L0','','M983,983 L979,966 L979,890 L966,890 L966,838 L1017,838 L1017,851 L1030,851 L1030,838 L1083,838 L1083,851 L1136,851 L1136,877 L1083,877 L1083,890 L1030,890 L1030,877 L1017,877 L1017,890 L1005,890 L1005,964 L1009,968 L1004,982 L990,988 Z'),
 F%('floor-2','floor-L0','','M1083,941 L1083,954 L1069,954 L1068,973 L1065,983 L1056,984 L1046,978 L1039,968 L1043,965 L1043,954 L1030,954 L1030,902 L1083,902 L1083,915 L1136,915 L1136,941 Z'),
 F%('floor-5','context',' data-covered="no"','M1136,851 L1184,851 L1184,877 L1136,877 Z'),
 F%('floor-6','context',' data-covered="no"','M1136,915 L1184,915 L1184,941 L1136,941 Z')])
sub('wall-t3ec67',[W%('wall-tf0747','M1083,851 L1136,851'),W%('wall-t1439c','M1083,941 L1136,941')])
sub('wall-t52173',[W%('wall-t60b46','M1083,877 L1136,877'),W%('wall-t8e44c','M1083,915 L1136,915')])
open(p,'w').write(s)
