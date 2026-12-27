import re
p='out/drawing.svg'; s=open(p).read()
tok=dict(re.findall(r'\.(rm-[\w-]+)(\{[^}]*\})',open('style/tokens.css').read()))
def el(i): 
    m=re.search(r'<path id="%s"[^>]*/>\n'%i,s); assert m,i; return m.group(0)
def d(i): return re.search(r' d="([^"]*)"',el(i)).group(1)
def setd(i,v):
    global s; o=el(i); s=s.replace(o,re.sub(r' d="[^"]*"',' d="%s"'%v,o))
def rm(i):
    global s; s=s.replace(el(i),'')
# pool hall: smooth waves
oldN,oldS=d('wall-tee196'),d('wall-t2b702')
N=('M973,1050 Q973,1038 980,1038 Q984,1038 986,1040 Q991,1044 996,1040 Q1002,1036 1007,1040 Q1013,1044 1018,1040 Q1024,1036 1030,1040 Q1035,1044 1041,1040 Q1047,1036 1052,1040 Q1058,1044 1062,1040 '
 'Q1067,1036 1071,1038 Q1076,1042 1072,1049 Q1068,1054 1072,1060 Q1076,1065 1072,1071 Q1068,1077 1072,1082 Q1076,1088 1072,1094 Q1068,1099 1072,1105 Q1076,1110 1072,1116 Q1068,1121 1072,1126 Q1076,1131 1074,1136 Q1070,1139 1062,1139')
S=('M1050,1139 Q1044,1139 1041,1137 Q1036,1133 1031,1137 Q1025,1141 1019,1137 Q1013,1133 1007,1137 Q1002,1141 996,1137 Q990,1133 985,1137 Q979,1140 975,1135 '
 'Q973,1130 976,1125 Q980,1120 976,1115 Q972,1109 976,1103 Q980,1098 976,1093 Q972,1087 976,1081 Q980,1076 976,1071 Q973,1067 973,1062')
f=d('floor-1')
for o,n in((oldN,N),(oldS,S)):
    assert o[1:] in f; f=f.replace(o[1:],n[1:])
setd('floor-1',f); setd('wall-tee196',N); setd('wall-t2b702',S)
rm('wall-1')                                   # pool edge: the decorator's (S-04)
# one line where two met end to end
def rev(x): return 'M'+' L'.join(reversed(x[1:].split(' L')))
def tail(x): return ' L'+x.split(' L',1)[1]
setd('wall-t0d3a7',rev(d('wall-t0efd5'))+tail(d('wall-t0d3a7'))+tail(rev(d('wall-taaeb2')))); rm('wall-t0efd5'); rm('wall-taaeb2')
setd('wall-t0318c',d('wall-tff59e')+tail(d('wall-t0318c'))); rm('wall-tff59e')
setd('wall-t9d629',d('wall-t7dc5d')+tail(d('wall-t9d629'))); rm('wall-t7dc5d')
# ways past the exits (E-02)
setd('floor-2','M858,704 L870,704 L870,740 L858,740 Z')
setd('floor-5','M1242,1344 L1254,1344 L1254,1308 L1242,1308 Z')
setd('floor-3','M887,1242 L839,1242 L839,1254 L887,1254 Z')
# trapdoor room on level 1 over the corridor
setd('floor-4','M1178,1056 L1190,1056 L1190,1370 L1242,1370 L1242,1344 L1254,1344 L1254,1382 L1178,1382 Z')
o=el('floor-6'); oc=d('floor-6')
s=s.replace(o,f'<path id="floor-6" class="rm-f-floor_built" data-layer="floor-L1" d="{oc}"/>\n<path id="wall-2" class="rm-s-wall_built" data-layer="walls" d="{oc}"/>\n')
used=sorted(set(re.findall(r'class="([^"]+)"',s)))
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+''.join('.%s%s\n'%(c,tok[c]) for c in used)+m[2],s,flags=re.S)
open(p,'w').write(s)
