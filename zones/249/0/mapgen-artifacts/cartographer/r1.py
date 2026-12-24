import re
p='out/drawing.svg';s=open(p).read()
def line(i,layer,sub,pts): return f'<path id="{i}" class="rm-s-room" data-layer="{layer}"{sub} d="'+' '.join('M'+' L'.join(q.split()) for q in pts)+'"/>'
def put(i,*new):
    global s
    s,n=re.subn(rf'<path id="{i}" [^>]*/>','\n'.join(new),s); assert n==1
for i,w in (('floor-15','wall-17'),('floor-18','wall-18')):
    s,n=re.subn(rf'(<path id="{i}" [^>]*data-layer=")interiors',r'\1walls-hidden',s); assert n==1; s=s.replace(f'id="{i}"',f'id="{w}"')
a=' data-sub-area="490"'
put('floor-16',line('floor-16','interiors',a,['921,1079 914,1077 905,1082 898,1092 898,1093']),
 line('wall-15','walls-hidden',a,['941,1114 937,1109 937,1096 921,1079','898,1093 899,1098 912,1114 920,1117 931,1115 935,1120']))
a=' data-sub-area="491"'
put('floor-17',line('floor-17','interiors',a,['1094,1026 1094,1036','1102,1037 1102,987 1098,983 1081,983 1078,986 1075,986 1070,978 1060,978 1054,984 1054,993 1060,999 1070,999 1075,993 1078,993 1077,1011 1075,1011 1070,1003 1060,1003 1054,1009 1054,1018 1060,1024 1070,1024 1075,1018 1078,1018 1079,1022 1084,1028 1084,1037']),
 line('wall-16','walls-hidden',a,['1094,1036 1094,1050 1075,1051 1072,1055 1072,1078 1076,1085 1083,1089 1084,1101','1092,1101 1093,1089 1100,1085 1104,1078 1102,1050 1102,1037']))
open(p,'w').write(s)
