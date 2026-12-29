p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
T='"/>\n<path id="%s" data-layer="walls" class="rm-s-wall_built" d="%s"/>'
rep('M848,1124 L862,1110"/>','M848,1124 L862,1110'+T%('ledge-4','M846,1090 L834,1104 L840,1110'))
rep('M1229,934 L1216,945 L1222,959"/>','M1229,934 L1216,946 L1222,959'+T%('ledge-5','M1237,936 L1244,944'))
rep('M1324,1251 L1316,1264','M1341,1260 L1325,1251 L1316,1264')
rep('M1343,1267 L1335,1281','M1342,1268 L1335,1281')
open(p,'w').write(s)
