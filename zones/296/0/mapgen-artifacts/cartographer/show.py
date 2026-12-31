import re,sys
t=open('out/drawing.svg').read()
for i in sys.argv[1:]: print(re.search(r'<path id="%s"[^>]*>'%i,t).group(0))
