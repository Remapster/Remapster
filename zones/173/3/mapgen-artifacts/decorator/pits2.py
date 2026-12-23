import re,sys
t=open('out/decor.svg').read(); src=open('scratch/draw.py').read()
for i in '1234':
  d=re.search(r"'pit-%s','([^']*)'"%i,src)[1]
  t=re.sub(r'<path id="pit-%s".*?/>'%i,'<path id="pit-%s" class="%s" data-layer="landmarks" d="%s"/>'%(i,sys.argv[1],d),t)
open('out/decor.svg','w').write(t)
