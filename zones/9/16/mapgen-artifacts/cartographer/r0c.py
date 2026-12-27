import re,sys
p='out/drawing.svg'; s=open(p).read()
ctx=sys.argv[1]=='context'
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('d="M979,890 L979,966 L983,983"','d="M979,890 L979,966 L983,983 A58 58 0 0 0 967,1032"')
s,n=re.subn(r'<path id="wall-t00a5f"[^>]*/>\n','',s); assert n==1
A='L966,890 L966,838 L1017,838 L1017,851 L1030,851 L1030,838 L1083,838 L1083,851 '
B='L1083,877 L1083,890 L1030,890 L1030,877 L1017,877 L1017,890 L1005,890 L1005,964 L1009,968 L1004,982 L990,988 Z'
C='L1083,941 L1083,954 L1069,954 L1068,973 L1065,983 L1056,984 L1046,978 L1039,968 L1043,965 L1043,954 L1030,954 L1030,902 L1083,902 L1083,915'
start='M983,983 L979,966 L979,890 '
F='<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="%s"/>'
if ctx:
    new=F%(start+A+'L1136,851 L1136,877 '+B+' M1136,915 L1136,941 '+C+' Z')
    new+='\n<path id="floor-5" class="rm-f-floor_built" data-layer="context" d="M1136,851 L1197,851 L1197,941 L1136,941 L1136,915 L1171,915 L1171,877 L1136,877 Z"/>'
else:
    new=F%(start+A+'L1197,851 L1197,941 '+C+' L1171,915 L1171,877 '+B)
s,n=re.subn(r'<path id="floor-1"[^>]*/>',new,s); assert n==1
open(p,'w').write(s)
