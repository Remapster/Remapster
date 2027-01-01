import re,subprocess
svg=open('out/drawing.svg').read()
def d(i): return re.search(r'id="%s"[^>]* d="([^"]*)"'%i,svg)[1]
def setd(i,old,new):
    o=d(i); assert o.count(old)==1,(i,old,o.count(old)); run('set',i,'d='+o.replace(old,new))
def run(*a): print(subprocess.run(['./mgpy','svgq.py',*a],capture_output=True,text=True,check=True).stdout.strip()[:200])
M=lambda s: re.sub(r'(\d+) (\d+)',lambda m:f'{2048-int(m[1])} {m[2]}',s)
L=lambda p:f'<path id="ledge-auto" class="rm-s-wall" data-layer="walls" d="{p}"/>'
step='M704 1264 L710 1266 L722 1262 L731 1260 L738 1260'; ramp='M696 1073 L670 1096'
for p,g in((step,'inner-court'),(ramp,'middle-ring')):
    run('add',g+'-west',L(p)); run('add',g+'-east',L(M(p)))
a,b='M582 1150 L582 1165','M598 1119 L580 1148 L582 1165'
setd('ledge-212',a,b); setd('ledge-263',M(a),M(b))
setd('floor-190','L991 1303 L998 1282','L991 1303 L998 1299')
setd('floor-241','L1050 1282 L1057 1303','L1050 1299 L1057 1303')
setd('floor-187','L627 1265','L625 1270'); setd('floor-238','L1421 1265','L1423 1270')
setd('floor-186','L758 818 L796 802','L758 818 L762 812 L796 802')
setd('floor-237','L1252 802 L1290 818','L1252 802 L1286 812 L1290 818')
