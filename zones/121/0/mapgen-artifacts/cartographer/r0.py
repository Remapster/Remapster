import re
P='out/drawing.svg'; s=open(P).read()
def sub(id_,old,new):
    global s
    m=re.search(r'<path id="%s"[^>]*? d="([^"]*)"'%id_,s); d=m.group(1)
    assert d.count(old)==1,(id_,old,d.count(old))
    s=s[:m.start(1)]+d.replace(old,new)+s[m.end(1):]
def add(after,xml):
    global s
    m=re.search(r'<path id="%s"[^>]*/>\n'%after,s); s=s[:m.end()]+xml+'\n'+s[m.end():]
# tunnels
sub('floor-1','L1046,925 L1045,913 L1052,910 L1052,899 L1037,904 L1034,915 L1034,933','L1046,925 L1046,921 L1034,921 L1034,933')
sub('wall-t5ec88','L1046,925 L1045,913 L1052,910','L1046,925 L1046,921')
sub('wall-tfcf56','M1052,899 L1037,904 L1034,915 L1034,933','M1034,921 L1034,933')
sub('floor-1','L1334,1040 L1341,1037 L1341,1027 L1340,1026 L1325,1032 L1322,1043 L1322,1058','L1334,1048 L1322,1048 L1322,1058')
sub('wall-te39b3','L1334,1040 L1341,1037','L1334,1048')
sub('wall-t1cb80','M1341,1027 L1340,1026 L1325,1032 L1322,1043 L1322,1058','M1322,1048 L1322,1058')
sub('floor-1','L715,1264 L718,1273 L733,1278 L733,1266 L726,1263 L726,1251','L715,1256 L726,1256 L726,1251')
sub('wall-t2afdc','L715,1264 L718,1273 L733,1278','L715,1256')
sub('wall-t5f6ce','M733,1266 L726,1263 L726,1251','M726,1256 L726,1251')
T={'wall-tfcf56':('7',"M1034,921 L1034,915 L1037,904 L1055,898 L1057,908 L1045,913 L1046,921"),
'wall-te39b3':('8',"M1322,1048 L1322,1043 L1325,1032 L1343,1025 L1345,1035 L1334,1040 L1334,1048"),
'wall-t2afdc':('9',"M715,1256 L715,1264 L718,1273 L735,1279 L737,1268 L726,1263 L726,1256")}
for i,(a,(n,d)) in enumerate(T.items(),1):
    add(a,f'<path id="floor-{n}" class="rm-f-paper" data-layer="floor-L0" d="{d}Z"/>\n<path id="covered-{i}" class="rm-s-trail" data-layer="walls" d="{d}"/>')
# pits
def pit(after,n,d): add(after,f'<path id="wall-{n}" class="rm-s-wall" data-layer="walls" data-pit="1" d="{d}"/>')
sub('floor-1','L637,1036 L653,1033','L637,1036 L647,1034 L653,1033')
sub('wall-t9bc7b','L637,1036 L653,1033 L659,1039 L658,1044','L637,1036 L647,1034')
sub('wall-te6791','M658,1044 L646,1044','M646,1044')
pit('wall-te6791',4,'M647,1034 L653,1033 L659,1039 L658,1044 L646,1044 L645,1039Z')
sub('wall-te8668','L909,1029 L914,1034 L917,1034 L917,1039 L914,1043 L907,1043','L909,1029')
sub('wall-tfb3fa','M907,1043 L905,1035','M905,1035')
pit('wall-tfb3fa',5,'M909,1029 L914,1034 L917,1034 L917,1039 L914,1043 L907,1043 L905,1035 L906,1031Z')
sub('wall-t17ff0','L907,1252 L914,1260 L914,1267 L906,1270 L902,1261 L898,1257 L894,1257','L907,1252')
sub('wall-t9c713','M894,1257','M902,1261 L898,1257 L894,1257')
pit('wall-t17ff0',6,'M907,1252 L914,1260 L914,1267 L906,1270 L902,1261 L903,1256Z')
m=re.search(r'<path id="wall-t97ae8"[^>]*? d="M([^"]*)Z"',s)
a,b=m.group(1).split(' L1205,1237 L1200,1238 L1196,1234 L1197,1227 L')
s=s[:m.start(1)-1]+'M'+b+' L'+a+s[m.end(1)+1:]
pit('wall-t97ae8',7,'M1200,1226 L1206,1228 L1205,1233 L1205,1237 L1200,1238 L1196,1234 L1197,1227Z')
ids=re.findall(r' id="([^"]+)"',s); assert len(ids)==len(set(ids))
open(P,'w').write(s)
