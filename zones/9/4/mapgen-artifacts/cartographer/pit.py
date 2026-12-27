import re,json
p='out/drawing.svg'; s=open(p).read()
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
for i in ['floor-9','wall-9','wall-10','wall-t73300','ledge-t00dcd','ledge-t466c2','ledge-t62e6a','ledge-t0a0bb','ledge-t9b553']: drop(i)
d=('M983,983 A58,58 0 0 1 1039,968 C1035,980 1039,989 1050,990 L1058,998 C1059,1009 1068,1013 1080,1009 '
 'A58,58 0 0 1 1080,1039 C1068,1035 1059,1039 1058,1050 L1050,1058 C1039,1059 1035,1068 1039,1080 '
 'A58,58 0 0 1 1009,1080 C1013,1068 1009,1059 998,1058 L990,1050 C989,1039 980,1035 968,1039 '
 'A58,58 0 0 1 967,1032 H1005 A21,21 0 1 0 1005,1016 H980 C980,1011 982,1006 987,1001 C992,996 990,987 983,983 Z')
s,n=re.subn(r'<path id="wall-te09d0"[^>]*/>','<path id="wall-te09d0" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="%s"/>'%d,s); assert n==1
o='M954,1005 H966 L968,1009 A58,58 0 0 0 968,1039'; assert o in s
s=s.replace(o,'M954,1005 H966 L968,1009 A58,58 0 0 0 967,1032')
open(p,'w').write(s)
