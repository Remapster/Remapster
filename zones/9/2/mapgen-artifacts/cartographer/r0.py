import re
p='out/drawing.svg'; s=open(p).read()
def d(i,new):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+new,s); assert n==1,i
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
# W-12: the open shaft is a pit; platform and bridge stay floor
rm('floor-14'); rm('wall-ta1c56'); rm('wall-t641b7')
d('wall-td5423','M1016,1068 A45,45 0 0 1 979,1024 A45,45 0 0 1 1024,979 A45,45 0 0 1 1069,1024 A45,45 0 0 1 1032,1068 L1032,1043 A21,21 0 0 0 1045,1024 A21,21 0 0 0 1024,1003 A21,21 0 0 0 1003,1024 A21,21 0 0 0 1016,1043 Z')
s=s.replace('<path id="wall-td5423"','<path id="wall-td5423" data-pit="1"')
s=s.replace('<path id="wall-46"','<path id="wall-59" class="rm-s-wall_built" data-layer="walls" d="M1016,1068 L1024,1069 L1032,1068"/>\n<path id="wall-46"')
# E-02: same roofed corridor on both sides of the zone line
s=s.replace('<path id="floor-90"','<path id="floor-90" data-covered="no"')
open(p,'w').write(s)
