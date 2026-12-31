import re
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
W='<path id="%s" class="rm-s-wall" data-layer="walls"%s d="%s"/>'
U=' data-unreached="1"'
def d(i): return re.search(rf'<path id="{i}"[^>]*? d="([^"]*)"',s)[1]
north='1306,829 L1308,832 L1312,833 L1316,832 L1319,829'
south='1310,848 L1311,846 L1314,844 L1318,844 L1322,846'
southr=' L'.join(south.split(' L')[::-1])
w7='1310,848 L1312,852 L1320,860 L1321,870 L1318,873 L1312,873 L1301,859 L1297,857 L1288,859 L1284,858 L1267,857 L1255,846 L1254,841 L1254,826 L1256,818 L1261,810 L1268,804 L1272,803 L1278,806 L1294,807 L1305,819 L1306,829'
# floor-1: the rock inside the loop joins the rock outside at the boulders
f=d('floor-1'); subs=[t.strip() for t in f.split('Z') if t.strip()]
assert len(subs)==3 and subs[1].startswith('M1261,810')
e=subs[0]; assert e.count(' L1332,855 L1317,841 L1320,820 ')==1
e=e.replace(' L1317,841 ',f' L{southr} L{w7.split(" L",1)[1]} L{north.split(" L",1)[1]} ')
rep(f,f'{e} Z {subs[2]} Z')
# wall-6 cut in two, wall-7 opened
w6=d('wall-6'); a,b=w6.split(' L1317,841 L'); 
rep(W%('wall-6','',w6),'\n'.join([W%('wall-6','',a+' L1322,846'),W%('wall-29','','M1319,829 L'+b)]))
rep(W%('wall-7','',d('wall-7')),'\n'.join([W%('wall-7','','M'+w7),W%('wall-30','','M'+north),W%('wall-31','','M'+south)]))
# gallery: the ends of the arc south of the fences go to the walls they run on into
rep('d="M1092,857 L1069,858','d="M1095,857 L1092,857 L1069,858')
rep('L1172,858 L1148,857"/>','L1172,858 L1148,857 L1146,855"/>')
rep(W%('wall-12','',d('wall-12')),W%('wall-12',U,'M1095,857 L1097,852 L1097,844 L1100,838 L1104,830 L1108,827 L1114,825 L1126,825 L1132,826 L1138,831 L1141,839 L1145,846 L1146,855'))
rep(W%('wall-15','',d('wall-15')),'\n'.join([
 W%('wall-15',U,'M1108,857 L1104,849 L1104,845 L1110,839 L1118,838 L1130,838 L1137,843 L1140,850 L1138,855 L1136,857'),
 W%('wall-32','','M1136,857 L1131,862 L1130,867 L1110,867 L1108,864 L1108,857'),
 W%('wall-33','','M1095,857 L1100,856 L1105,856 L1108,857'),
 W%('wall-34','','M1136,857 L1139,857 L1142,856 L1146,855')]))
open(p,'w').write(s)
