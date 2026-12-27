import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%re.escape(i),'',s); assert n==1,i
for i in('wall-77','wall-78','wall-79','wall-80'): drop(i)
a1='A58,58 0 0,1 995,974 A58,58 0 0,1 1010,968 A58,58 0 0,1 1026,966 A58,58 0 0,1 1043,969'
a2='A58,58 0 0,1 1074,995 A58,58 0 0,1 1080,1008 A58,58 0 0,1 1082,1024 A58,58 0 0,1 1079,1042'
sub('A58,58 0 0,1 1043,969',a1); sub('A58,58 0 0,1 1079,1042',a2)   # the floor
sub('d="M954,980 L973,980 L982,984" ',f'd="M954,980 L973,980 L982,984 {a1} L1043,954" ')
sub('d="M1069,954 L1069,972 L1064,982"',f'd="M1069,954 L1069,972 L1064,982 {a2} L1082,1043 L1094,1043"')
# corridor and first room: one line round the corner
drop('wall-1'); drop('wall-2')
sub('d="M838,979 L838,966','d="M755,1232 L755,979 L838,979 L838,966')
sub('L838,1018 L838,1005"','L838,1018 L838,1005 L781,1005 L781,1232"')
open(p,'w').write(s)
