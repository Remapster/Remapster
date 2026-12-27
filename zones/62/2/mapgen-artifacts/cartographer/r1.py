import re,json
p='out/drawing.svg';s=open(p).read()
def el(i): return re.search(rf'<path id="{i}" [^>]*/>',s).group(0)
def rep(i,a,b):
    global s
    e=el(i);assert e.count(a)==1,(i,a,e.count(a));s=s.replace(e,e.replace(a,b))
def after(i,x):
    global s
    e=el(i);s=s.replace(e,e+'\n'+x)
W=lambda i,d,c='rm-s-wall',l='walls',x='':f'<path id="{i}" data-layer="{l}" class="{c}"{x} d="{d}"/>'
def split(i,a,b,mid,new):   # the wall ends at a, a new one goes on from b
    e=el(i);d=re.search(r' d="([^"]*)"',e).group(1);k=a+mid+b;assert d.count(k)==1,(i,k)
    h,t=d.split(k);rep(i,d,h+a);after(i,W(new,'M'+b+t))
# F002
split('wall-8','1037,791','1044,796',' L1039,796 L','wall-80')
split('wall-11','1066,799','1078,797',' L1069,797 L','wall-81')
rep('floor-1','1037,791 L1039,796 L1044,796','1037,791 L1041,785 L1048,783 L1052,787 L1052,792 L1044,796')
rep('floor-1','1066,799 L1069,797 L1078,797','1066,799 L1061,796 L1061,790 L1063,787 L1071,787 L1077,792 L1078,797')
after('wall-56',W('wall-82','M1037,791 L1041,785 L1048,783 L1052,787 L1052,792 L1044,796 L1039,796 Z',x=' data-pit="1"')+'\n'+W('wall-83','M1066,799 L1061,796 L1061,790 L1063,787 L1071,787 L1077,792 L1078,797 L1069,797 Z',x=' data-pit="1"'))
# F007
split('wall-16','1108,923','1139,926',' L1109,926 L','wall-84');rep('wall-84','M1139,926','M1126,926 L1139,926')
old=re.search(r'd="([^"]*)"',el('wall-58')).group(1)
rep('wall-58',old,'M1108,923 L1109,926 L1126,926 L1130,920 L1135,911 L1136,905 L1131,900 L1123,900 L1115,904 L1108,903 L1107,910 Z')
e=el('floor-1');h=re.search(r' ?M1129,920[^MZ]*Z',e).group(0);rep('floor-1',h,'')
rep('floor-1','1108,923 L1109,926 L1130,926 L1139,926','1108,923 L1107,910 L1108,903 L1115,904 L1123,900 L1131,900 L1136,905 L1135,911 L1130,920 L1126,926 L1139,926')
# F001
after('wall-63',W('ledge-1','M1345,1444 L1348,1449 L1347,1456 L1348,1463')+'\n'+W('ledge-2','M1408,1444 L1404,1449 L1405,1456 L1404,1463'))
# F003
old=re.search(r' d="([^"]*)"',el('floor-5')).group(1);rep('floor-5',old,'M598,835 L618,835 L617,842 L618,872 L599,872 L598,861 Z')
# F005, F006
after('wall-26',W('wall-85','M1229,1111 L1228,1116 L1228,1130',l='walls-hidden'))
after('wall-69',W('wall-86','M1472,1111 L1472,1115','rm-s-wall_built')+'\n'+W('wall-87','M1472,1125 L1472,1129','rm-s-wall_built'))
open(p,'w').write(s)
R=[('F001','Drew a natural ledge on each side of the platform, from the pools wall-62 and wall-63 south to the hall\'s wall. The ramp from the north stays open.',['ledge-1','ledge-2']),
('F002','Drew both pools at the mouth as pits and took their floor out. They share the hall\'s wall where they touch it. The way between them is open, 9 px between the outlines.',['wall-82','wall-83','wall-8','wall-80','wall-11','wall-81','floor-1']),
('F003','The road past the exit now runs straight south to y 872 and is open there; the turn east is gone.',['floor-5']),
('F005','Added the west side of the low chamber on walls-hidden, from the corridor\'s wall at (1229,1111) to wall-19 at (1228,1130).',['wall-85']),
('F006','Added the two short built pieces at x 1472, y 1111 to 1115 and y 1125 to 1129; the way between them is open.',['wall-86','wall-87']),
('F007','The south side of the pool now lies on the hall\'s wall from (1109,926) to (1126,926), as one line; the strip of floor is gone.',['wall-58','wall-16','wall-84','floor-1'])]
json.dump([dict(id=a,reply='fixed',text=b,changed=c) for a,b,c in R],open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
t+='\n## Round r1\n\nAll six findings are fixed; the answers are in `replies.json`. In short: ledges beside the platform in K-11, two more lava pools in H-6, a straight road past exit z1qk, the west side of the low chamber, a doorway at `_1q9`, and one line where the south pool in I-7 meets the wall. Nothing else in the drawing was changed.\n'
t=t.replace('Only the frames of the eight inner doors are built','Only the door frames are built')
open('out/report.md','w').write(t)
