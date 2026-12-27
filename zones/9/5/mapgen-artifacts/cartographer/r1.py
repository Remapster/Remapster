import re,sys
v=sys.argv[1];s=open("scratch/r1base.svg").read()
def d(i,n):
    global s
    s,k=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+n,s);assert k==1
E="L1133,980 L1133,1005 C1125,1016 1125,1032 1133,1043 L1133,1069 L1107,1069 L1107,1083 L1095,1083"
F="M1133,966 L1133,980 L1108,980 L1108,%d L1095,%d L1095,966 Z"
d("wall-t6fe44","M1095,1003 L1095,966 L1146,966 L1146,979 L1157,979")
d("floor-16",F%(1003,1003))
if v=="A": d("wall-te849f","M1108,980 "+E+" L1095,1003 L1108,1003 Z")
if v=="C": d("wall-te849f","M1108,1003 L1108,980 "+E+" L1095,1003")
if v=="B":
    d("floor-16",F%(984,984))
    d("wall-te849f","M1108,980 "+E+" L1095,1016 L1108,1016 Z")
    s=re.sub(r'(<path id="floor-16"[^>]*/>\n)',r'\1<path id="floor-20" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M1095,984 L1108,984 L1108,1016 L1095,1016 Z"/>\n',s)
open("out/drawing.svg","w").write(s)
