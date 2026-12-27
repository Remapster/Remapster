p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('L228,1163 L212,1156 L198,1153 L166,1153 L158,1162 L150,1161"/>','L228,1163 L212,1156 L198,1153"/>\n<path id="wall-10" data-layer="walls" class="rm-s-wall" d="M166,1153 L158,1162 L150,1161"/>')
r('d="M150,1262 L164,1258 L177,1257 L184,1244 L194,1252 L206,1246 L213,1262','d="M150,1262 L164,1258 L177,1257 L184,1244"/>\n<path id="wall-11" data-layer="walls" class="rm-s-wall" d="M206,1246 L213,1262')
r('<path id="ledge-2" data-layer="walls"','<path id="ledge-2" data-layer="walls" data-pit="1"')
r('L198,1196 L196,1172 L198,1153"/>','L198,1196 L196,1172 L198,1153 Z"/>')
r('<path id="ledge-3" data-layer="walls"','<path id="ledge-3" data-layer="walls" data-pit="1"')
r('L200,1223 L208,1234 L206,1246"/>','L200,1223 L208,1234 L206,1246 L198,1256 L190,1253 Z"/>')
open(p,'w').write(s)
