import re
p='out/drawing.svg';s=open(p).read()
n=re.search(r'id="(M1108,923[^"]*)"',s).group(1)
s=re.sub(r'<path id="M1108,923[^>]*/>',lambda m:'<path id="wall-58" data-layer="walls" class="rm-s-wall" data-pit="1" d="'+n+'"/>',s)
open(p,'w').write(s)
