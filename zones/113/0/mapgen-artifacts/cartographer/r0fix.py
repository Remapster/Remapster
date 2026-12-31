import re
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
def one(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
def line(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
line('ledge-5','M1081,945 L1084,944 L1098,944')
line('ledge-6','M1077,973 L1082,973 L1087,976 L1094,978 L1097,981')
for i,old,new in [
 ('wall-3','M904,663 L903,666 L900,667 L897,666 L897,663 L897,660 L900,659 L903,661 Z','M902,660 L904,661 L905,664 L905,666 L903,668 L900,667 L899,664 L900,661 Z'),
 ('wall-17','M1153,885 L1156,883 L1159,885 L1160,888 L1159,891 L1156,891 L1153,891 L1152,888 Z','M1158,883 L1160,885 L1161,888 L1160,891 L1158,893 L1156,891 L1155,888 L1156,885 Z'),
 ('wall-18','M1057,1045 L1060,1043 L1063,1044 L1064,1047 L1063,1051 L1060,1052 L1057,1050 L1055,1047 Z','M1062,1044 L1064,1045 L1065,1048 L1064,1051 L1062,1053 L1060,1051 L1059,1048 L1060,1045 Z')]:
    line(i,'@@'); one(old,new); one('@@',new)
open(p,'w',encoding='utf-8',newline='').write(s)
