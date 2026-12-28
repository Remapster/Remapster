import re
s=open('out/drawing.svg').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
def D(p): return 'M'+' L'.join(p.split())
def setd(i,p,kind=None):
    global s
    m=re.search(rf'<path id="{re.escape(i)}"[^>]*? d="([^"]*)"',s);assert m,i
    s=s[:m.start(1)]+D(p)+s[m.end(1):]
def getd(i): return re.search(rf'<path id="{re.escape(i)}"[^>]*? d="([^"]*)"',s)[1][1:].replace(' L',' ')
def after(i,x):
    global s
    m=re.search(rf'<path id="{re.escape(i)}"[^>]*/>\n?',s);assert m,i
    s=s[:m.end()]+x+'\n'+s[m.end():]
def new(i,p,layer='walls',cls='rm-s-wall'): return f'<path id="{i}" class="{cls}" data-layer="{layer}" d="{D(p)}"/>'
# F001
old=['901,780 902,765 901,755 909,747 926,740 928,735 927,732 921,730 909,719 897,717 892,720 885,729 877,731 867,732 864,734 864,738 866,740 881,741 886,747 890,766 890,783',]
nw='901,780 902,765 901,755 909,747 919,742 928,742 928,729 920,729 909,719 897,717 892,720 885,729 877,729 864,729 864,742 881,742 886,747 890,766 890,783'
setd('wall-38','901,780 902,765 901,755 909,747 919,742 928,742')
after('wall-38',new('wall-104','928,729 920,729 909,719 897,717 892,720 885,729 877,729 864,729')+'\n'+new('wall-105','864,742 881,742 886,747 890,766 890,783'))
F=getd('floor-1');ok=0
for a,b in((old[0],nw),(' '.join(old[0].split()[::-1]),' '.join(nw.split()[::-1]))):
    # ring may start inside the run: compare the middle part only
    A=a.split();B=b.split();x=' '.join(A[3:-3]);y=' '.join(B[3:-3])
    if x in F: F=F.replace(x,y);ok=1
assert ok,'floor'
m=re.search(r'<path id="floor-1"[^>]*? d="([^"]*)"',s);s=s[:m.start(1)]+'M'+F.replace(' ',' L').replace('Z LM','Z M')+s[m.end(1):]
after('floor-1','\n'.join(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="context" d="{D(p)}Z"/>' for n,p in((32,'928,729 962,729 962,742 928,742'),(33,'864,729 830,729 830,742 864,742'))))
# F002 F006 F003
after('ledge-102',new('ledge-160','1113,928 1110,931 1109,935 1107,939'))
after('ledge-79.1',new('ledge-161','665,1056 663,1053 661,1050 661,1047'))
setd('ledge-30','1164,881 1161,883 1152,883 1146,879 '+getd('ledge-30'))
s=re.sub(r'<path id="ledge-45"[^>]*/>\n','',s)
# F004
setd('ledge-13','1403,1052 1404,1055 1401,1059 1392,1059 '+getd('ledge-13'))
setd('ledge-52',getd('ledge-52')+' 1406,1068 1409,1064 1412,1062')
setd('ledge-155.1','1350,1140 1354,1138 1357,1134 1360,1128 1364,1122 1364,1115 1361,1109 1356,1104 1350,1100 '+getd('ledge-155.1'))
setd('ledge-t6b216.1','761,1116 755,1117 '+getd('ledge-t6b216.1'))
setd('ledge-64',getd('ledge-64')+' 766,1103 766,1109')
setd('ledge-78',getd('ledge-78')+' 1291,1170 1292,1174 1295,1180 1297,1186')
setd('ledge-154.2',getd('ledge-154.2')+' 1172,1053 1172,1060 1169,1066 1165,1070 1158,1075')
after('ledge-154.2',new('ledge-162','1158,1075 1149,1075','walls-hidden')+'\n'+new('ledge-163','1149,1075 1144,1072 1137,1069 1133,1065 1131,1062'))
setd('wall-95','1149,1117 1149,1070');setd('wall-96','1158,1070 1158,1117')
setd('ledge-154.1','1131,1062 1131,1053');setd('ledge-155.4','1342,1140.4 1350,1140');setd('floor-12','1158,1070 1158,1117 1149,1117 1149,1070Z')
open('out/drawing.svg','w').write(s)
