import re
p='out/drawing.svg'; s=open(p).read()
m=re.search(r'(<path id="wall-3" [^>]*? d=")([^"]*)("/>)',s)
d=m[2]; a=d.index('L380,1017')+len('L380,1017'); b=d.index(' L381,1031')
ring='M380,1017'+d[a:b]+' L381,1031'
new=m[1]+d[:a]+' L379,1024'+d[b:]+m[3]+'\n<path id="wall-965" class="rm-s-wall" data-layer="walls" data-unreached="1" d="'+ring+'"/>'
open(p,'w').write(s[:m.start()]+new+s[m.end():])
