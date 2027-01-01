import re,subprocess
P='out/drawing.svg'
s=subprocess.run(['git','show','HEAD:out/drawing.svg'],capture_output=True,text=True).stdout
def d(i,new=None,sub=()):
    global s
    m=re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s);assert m,i
    v=new or m[1]
    for a,b in sub: assert v.count(a)==1,(i,a); v=v.replace(a,b)
    s=s[:m.start(1)]+v+s[m.end(1):]
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s);assert n==1,i
# low-west-tunnel-goes-on
d('floor-20',sub=[('M708,1107 L716,1111 L721,1109 L721,1108 L722,1108 L722,1107 L721,1107 L721,1106 L726,1107','M708,1107 L716,1109 L724,1107 L726,1107')])
d('wall-23','M699,1107 L701,1108 L708,1107 L716,1109 L724,1107')
d('wall-29','M717,1103 L721,1100 L725,1100 L731,1099')
d('wall-31','M747,1062 L748,1071 L751,1075 L749,1079')
d('wall-33','M755,1083 L759,1077 L756,1068 L757,1064')
d('wall-32','M779,1048 L782,1046 L781,1041 L777,1038 L773,1036')
# way-out-in-low-tunnel
d('wall-26','M866,1108 L873,1108 L880,1106 L884,1100')
d('wall-25','M853,1148 L855,1140 L852,1131 L852,1127')
d('wall-27','M825,1164 L820,1164 L815,1167 L813,1174 L814,1178')
rm('wall-24')
# top-tunnel-over-middle
d('wall-49',sub=[('M854,1186 L852,1181 L851,1179 L855,1172','M858,1186 L854,1179 L855,1172')])
d('wall-50',sub=[(' L844,1178 L844,1182 L843,1186',' L843,1178 L839,1186')])
d('floor-42',sub=[(' L844,1178 L844,1182 L843,1186 L854,1186 L852,1181 L851,1179 L855,1172',' L843,1178 L839,1186 L858,1186 L854,1179 L855,1172')])
d('floor-34','M839,1186 L842,1194 L855,1194 L858,1186 Z')
d('wall-34',sub=[(' L843,1176 L844,1179',' L843,1176')])
d('wall-45','M842,1165 L849,1167 L851,1170 L853,1177 L852,1195')
d('wall-60','M843,1176 L845,1188 L842,1195'); rm('wall-61')
d('wall-35','M842,1195 L841,1198 L844,1205 L844,1217 L842,1222')
d('wall-41',sub=[(' L861,1196 L856,1195',' L861,1196 L852,1195')])
d('floor-26',sub=[('M844,1183 L845,1188','M844,1183 L845,1188')])
open(P,'w').write(s)
