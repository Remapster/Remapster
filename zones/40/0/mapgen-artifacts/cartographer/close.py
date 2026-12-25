import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def L(t): return ' '.join('L'+x for x in t.split())
def rev(t): return ' '.join(reversed(t.split()))
def setd(i,f):
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)"'%i,s); d=f(m[2]); assert d!=m[2],i
    s=s[:m.start(2)]+d+s[m.end(2):]
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1
def rep(a,b):
    def f(d):
        assert d.count(a)==1,(a,d.count(a)); return d.replace(a,b)
    return f
# D-7, from the drawn walls' ends to the end of the ground
N='519,825 510,824 504,828 500,831 500,840 497,849 487,854 477,856 470,857 462,854 454,855 449,855'
S='515,843 505,844 502,854 494,857 492,866 483,872 474,870 468,866 460,864 454,863 449,862'
E='447,858'
setd('wall-td1b43',lambda d:d+' '+L(N+' '+E))
setd('wall-tccfd0',lambda d:'M'+(E+' '+rev(S)).replace(' ',' L')+' L'+d[1:])
setd('floor-1',rep('L525,822 L522,824 Z','L525,822 L523,823 '+L(N+' '+E+' '+rev(S))+' Z'))
rm('floor-14')
# I-9
W='1166,1146 1171,1152 1176,1159 1174,1167 1177,1178 1172,1183 1169,1192 1161,1195 1159,1205 1152,1208'
O='1193,1150 1192,1155 1188,1160 1194,1167 1194,1171 1190,1177 1192,1186 1189,1191 1170,1198 1167,1202 1164,1209 1164,1215'
E='1152,1216'
setd('wall-tb7e8e',lambda d:d+' '+L(W+' '+E))
setd('wall-tdef4f',lambda d:'M'+(E+' '+rev(O)).replace(' ',' L')+' L'+d[1:])
setd('floor-1',rep('L1156,1142 L1188,1142 L1186,1139','L1156,1141 '+L(W+' '+E+' '+rev(O))+' L1187,1141 L1186,1139'))
rm('floor-15')
# F-6 tunnel, closed at its far end; F001
A='725,714 718,709 710,702 708,690 710,675 716,672 724,672'
B='727,704 720,697 717,691 718,683'
setd('wall-17',lambda d:d+' '+L(A))
setd('wall-16',lambda d:d+' '+L(B+' 724,672'))
setd('floor-16',rep('L737,703 L735,712','L737,703 '+L(B+' '+rev(A))+' L735,712'))
rm('floor-17')
setd('wall-2',rep('M755,734','M762,735 L758,732 L755,734'))
setd('floor-1',rep('L771,728 L761,727 L759,731 L755,734','L762,735 L758,732 L755,734'))
open(p,'w').write(s)
