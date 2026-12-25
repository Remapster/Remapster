import re
p='out/drawing.svg';t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
def rm(i):
    global t
    t,n=re.subn(r'<path id="%s"[^>]*/>\n'%re.escape(i),'',t); assert n==1,i
def setd(i,d):
    global t
    t,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%re.escape(i),lambda m:m.group(1)+d,t); assert n==1,i
F,W='class="rm-f-floor_built"','class="rm-s-wall_built"'
# 7: west passage gone
rm('floor-4'); rm('wall-t44888')
setd('floor-7','M960,922 L966,922 L974,923 Q979,926 979,932 L979,935 L966,934 L960,934 Z')
setd('wall-tdd034','M966,922 L960,922 L960,934 L966,934')
# gallery floor: west walkway in, bulges gone / new
sub('L966,1003 L974,1001 Q979,998 979,992 Q979,986 974,983 L966,981 L966,978',
    'L966,998 L877,998 L877,1005 L851,1005 L851,979 L877,979 L877,986 L966,986 L966,978')
sub('L991,902 L994,902 L997,910 Q1000,915 1006,915 Q1012,915 1015,910 L1017,902 L1020,902','L991,902 L1020,902')
sub('L1094,902 L1114,902 L1114,896 L1127,896 L1127,902 L1139,902',
    'L1094,902 L1106,902 L1108,910 Q1111,915 1118,915 Q1124,915 1127,910 L1129,902 L1139,902')
sub('L1146,978 L1146,981 L1138,983 Q1133,986 1133,992 Q1133,998 1138,1001 L1146,1003 L1146,1006 L1138,1008 Q1133,1011 1133,1017 Q1133,1023 1138,1026 L1146,1029 L1146,1050','L1146,978 L1146,1050')
for i in ('wall-t0bec8','wall-t81a5e','wall-tb78a4','wall-t8c0a3'): rm(i)
setd('wall-te0e94','M966,1031 L966,998')
sub('<path id="wall-t22b13"','<path id="wall-tf833f" data-layer="walls" %s d="M966,986 L966,934"/>\n<path id="wall-t28ed5" data-layer="walls" %s d="M966,998 L877,998 L877,1005 L851,1005 L851,979 L877,979 L877,986"/>\n<path id="wall-tf56b6" data-layer="walls" %s d="M877,986 L966,986"/>\n<path id="wall-t00114" data-layer="walls" %s d="M1107,904 L1108,910 Q1111,915 1118,915 Q1124,915 1127,910 L1128,904"/>\n<path id="wall-t22b13"'%(W,W,W,W))
# low north way under the new bulge
sub('<path id="wall-1"','<path id="floor-8" data-layer="floor-L0" %s d="M1114,896 L1127,896 L1127,910 Q1124,915 1118,915 Q1115,915 1112,914 L1114,902 Z"/>\n<path id="wall-1"'%F)
# 2: island below, deck and bridge above
setd('floor-2','M1077,976 L1079,988 L1079,996 L1077,1008 L1070,1014 L1044,1014 L1036,1008 L1034,998 L1034,982 L1037,973 L1044,969 L1070,970 Z')
for i in ('wall-t34ce4','wall-t6ae6a','wall-td199f'): rm(i)
sub('id="ledge-t2655f" data-layer="walls"','id="ledge-t2655f" data-layer="walls-hidden"')
t=re.sub(r'(id="ledge-t2655f"[^>]* d="[^"]*L1079,988)"',r'\1 Z"',t)
sub('M1079,996 L1077,1008 L1070,1014 L1044,1014','M1079,996 L1077,1008 L1070,1014 L1044,1014')
arc='M1121,987 L1082,987 Q1079,970 1062,967 L1060,961 L1060,953 L1052,953 L1052,961 L1050,967 Q1033,970 1031,986 L1025,988 L1016,989 L1016,995 L1025,996 L1031,998 Q1033,1014 1050,1017 L1052,1023 L1052,1031 L1060,1031 L1060,1023 L1062,1017 Q1079,1014 1082,997 L1121,997'
tower='M1050,978 L1062,978 L1070,986 L1070,998 L1062,1006 L1050,1006 L1042,998 L1042,986 Z'
sub('</g>\n<g id="gallery"','<path id="floor-9" data-layer="floor-L1" %s fill-rule="evenodd" d="%s L1124,997 L1124,987 Z %s"/>\n<path id="wall-t4b47d" data-layer="walls" %s d="%s"/>\n<path id="wall-10" data-layer="walls" %s d="%s"/>\n</g>\n<g id="gallery"'%(F,arc,tower,W,arc,W,tower))
# gallery edge opens at the bridge
i=t.index('id="ledge-tfb2bf"');h,x=t[:i],t[i:]
a='L1126,1031 Q1114,1018 1126,1005 Q1114,992 1126,979 '
assert a in x
x=x.replace(a,'L1126,1031 Q1114,1018 1126,1005 Q1122,1001 1121,997 M1121,987 Q1122,983 1126,979 ',1)
t=h+x
open(p,'w').write(t)
