import re
p="out/drawing.svg";s=open(p).read()
def d(i,new,extra=""):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*? d=")[^"]*"'%i,lambda m:m[1]+new+'"',s);assert n==1,i
    if extra: s=s.replace(f'id="{i}"',f'id="{i}" {extra}')
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s);assert n==1,i
def after(i,line):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*/>\n)'%i,lambda m:m[1]+line+"\n",s);assert n==1,i
W='class="rm-s-wall_built" data-layer="walls"'
A="A57,57 0 0 "
# styles of today
tok={m[1]:m[0] for m in re.finditer(r'^\.([\w-]+)\{.*\}$',open("style/tokens.css").read(),re.M)}
s=re.sub(r'^\.([\w-]+)\{.*\}$',lambda m:tok[m[1]],s,flags=re.M)
s=s.replace(tok["rm-s-wall_built"],tok["rm-s-wall_built"]+"\n"+tok["rm-s-room"])
# corridor and lift hall
d("floor-2","M896,851 L896,877 L864,877 L864,851 Z")
d("floor-1","M896,851 L1005,851 L1005,970 A57,57 0 0 0 984,983 Q979,975 979,966 L979,877 L896,877 Z")
d("wall-te3520","M896,851 L1005,851 L1005,970 A57,57 0 0 1 1032,967")
d("wall-t3cbc9","M896,877 L979,877 L979,966 Q979,975 984,983")
R="A21,21 0 0 "
d("floor-3",f"M984,983 {A}1 1005,970 {A}1 1032,967 L1032,1005 {R}1 1045,1024 {R}1 1024,1045 {R}1 1003,1024 {R}1 1016,1005 L1016,982 C1008,982 1006,990 998,990 C992,990 988,989 984,983 Z")
after("floor-3",f'<path id="wall-tb4885" data-pit="1" {W} d="M1032,967 {A}1 1081,1024 {A}1 1024,1081 {A}1 967,1024 {A}1 984,983 C988,989 992,990 998,990 C1006,990 1008,982 1016,982 L1016,1005 {R}0 1003,1024 {R}0 1024,1045 {R}0 1045,1024 {R}0 1032,1005 Z"/>')
# east gallery
d("floor-16","M1133,966 L1133,980 L1095,980 L1095,966 Z")
d("wall-t6fe44","M1095,980 L1095,966 L1146,966 L1146,979 L1157,979")
after("wall-t6fe44",f'<path id="wall-4" {W} d="M1107,1083 L1115,1083"/>')
d("wall-te849f","M1095,980 L1133,980 L1133,1005 A33,33 0 0 0 1133,1043 L1133,1069 L1107,1069 L1107,1083 L1095,1083 Z",'data-hole="1"')
# south gallery
d("wall-te85f3","M966,1095 L1083,1095 L1083,1107 L1069,1107 L1069,1133 L1043,1133 A33,33 0 0 0 1005,1133 L979,1133 L979,1146 L966,1146 Z",'data-hole="1"')
d("wall-t75e52","M1083,1107 L1083,1115")
after("wall-t75e52",f'<path id="wall-5" {W} d="M979,1146 L979,1157"/>')
# west gallery
d("wall-tfdbb2","M877,1030 L890,1030 L890,1083 L877,1083 L877,1067 L853,1067 L853,1045 L877,1045 Z",'data-hole="1"')
d("wall-t7e498","M877,1083 L869,1083")
# drop hole: floor out
d("floor-11","M966,1157 H1018 V1210 H966 Z M988,1180 V1188 H996 V1180 Z")
# rooms with one door
for i,a in(("wall-t9f28b","north-east-room"),("wall-tdd8bf","east-room"),("wall-t1e925","south-east-room")):
    s,n=re.subn(r'id="%s" class="rm-s-wall_built" data-layer="walls"'%i,f'id="{i}" class="rm-s-room" data-layer="interiors" data-sub-area="{a}"',s);assert n==1
rm("ledge-tef17f");rm("ledge-tda036")
open(p,"w").write(s)
