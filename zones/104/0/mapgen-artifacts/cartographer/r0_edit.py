import re
p='out/drawing.svg'; s=open(p).read()
def d(i): return re.search(r'id="%s"[^>]* d="([^"]*)"'%re.escape(i),s).group(1)
def setd(i,new):
    global s
    old=d(i); a=s.index('id="%s"'%i); b=s.index(old,a); s=s[:b]+new+s[b+len(old):]
def pts(t): return 'M'+' L'.join(t.split())
def pre(i,t): setd(i,pts(t)+' L'+d(i)[1:])
def app(i,t): setd(i,d(i)+' L'+' L'.join(t.split()))
pre('ledge-2','942,1107 944,1116 946,1130 956,1135')
app('ledge-2','1064,1170 1098,1166 1105,1146 1129,1135 1136,1123 1134,1110 1113,1102 1101,1077 1081,1070 1070,1045 1052,1040 1043,1038')
pre('ledge-ta08ec','792,1108 784,1116 782,1129')
app('ledge-3','750,1239 752,1251 745,1263 732,1264 721,1274 718,1290 722,1305 715,1325 706,1328 691,1324 685,1303 670,1296 661,1304')
pre('ledge-t8a06a','904,1228 911,1221 913,1208')
app('ledge-1','968,1294 955,1297 948,1305')
w=d('wall-tefd77'); v=w[1:].split(' L'); i=v.index('1485,906'); j=v.index('1545,849')
setd('wall-tefd77','M'+' L'.join(v[:i+1]))
L='<path id="%s" class="rm-s-wall" data-layer="walls"%s d="%s"/>\n'
new=L%('wall-300',' data-unreached="1"','M'+' L'.join(v[i:j+1]))+L%('wall-301','','M'+' L'.join(v[j:]))
new+=L%('ledge-300','',pts('1235,1415 1239,1418 1242,1422 1246,1424 1254,1424 1257,1427 1260,1429'))
new+=L%('ledge-301','',pts('756,1002 764,1007 772,1008 783,1014 784,1021 782,1034 786,1047 784,1056 793,1068'))
new+=L%('chain-wall-1','',pts('1345,1181 1303,1223'))
s=re.sub(r'<path id="wall-2[23]"[^>]*/>\n','',s)
k=s.index('</g>\n<g id="exits"'); s=s[:k]+new+s[k:]
for f,c in(('floor-10','yes'),('floor-2','no')):
    s=s.replace('id="%s" class="rm-f-floor_field" data-layer="context"'%f,'id="%s" class="rm-f-floor_field" data-layer="context" data-covered="%s"'%(f,c))
open(p,'w').write(s)
