p='out/drawing.svg'; s=open(p).read()
i=s.index('</defs>')+7
open(p,'w').write(s[:i]+'\n</svg>\n')
