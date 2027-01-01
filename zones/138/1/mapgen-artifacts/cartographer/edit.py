import re
p='out/drawing.svg'; s=open(p).read()
def d(i,new):
    global s
    s,n=re.subn(r'(<path id="%s" [^>]*? d=")[^"]*'%i, lambda m:m[1]+new, s); assert n==1,i
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%i,'',s); assert n==1,i
d('floor-1','M787,851 L813,851 L813,858 L825,858 L825,870 L813,870 L813,877 L787,877 L787,870 L794,870 L794,858 L787,858 Z')
d('floor-5','M787,1133 L813,1133 L813,1126 L825,1126 L825,1114 L813,1114 L813,1107 L787,1107 L787,1114 L794,1114 L794,1126 L787,1126 Z')
d('floor-9','M787,914 L813,914 L813,979 L878,979 L878,986 L916,986 L916,998 L878,998 L878,1005 L813,1005 L813,1070 L787,1070 L787,1005 L732,1005 L732,999 L726,999 L726,985 L732,985 L732,979 L787,979 Z')
for i in ('wall-t9c911','wall-t80f91','wall-ta8a5d','wall-t8afd5'): rm(i)
for after,i,a,b in (('ledge-t9bca6','wall-6',858,870),('ledge-t9e116','wall-7',1114,1126)):
    assert f'id="{i}"' not in s
    s,n=re.subn(r'(<path id="%s" [^>]*/>\n)'%after, lambda m:m[1]+f'<path id="{i}" data-layer="walls" class="rm-s-wall_built" d="M794,{a} L794,{b}"/>\n',s); assert n==1
open(p,'w').write(s)
