p='out/drawing.svg'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
# floors follow the closed ends
r('L749,730 L755,720 L749,716 L741,726','L749,730 L755,720 L754,717 L752,715 L749,716 L741,726')
r('L727,1296 L720,1293 L716,1299 L723,1304','L727,1296 L720,1293 L717,1294 L715,1296 L716,1299 L723,1304')
i=s.index('<path id="wall-9"'); j=s.index('\n',i)+1
s=s[:j]+'''<path id="wall-23" class="rm-s-wall" data-layer="walls" d="M749,716 L752,715 L754,717 L755,720"/>
<path id="wall-24" class="rm-s-wall" data-layer="walls" d="M720,1293 L717,1294 L715,1296 L716,1299"/>
'''+s[j:]
open(p,'w',encoding='utf-8').write(s)
