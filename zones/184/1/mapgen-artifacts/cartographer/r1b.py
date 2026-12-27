s=open('scratch/build.py').read()
a="s=open('drawing.svg').read()\n"
assert s.count(a)==1
s=s.replace(a,"s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\\n</svg>\\n'\n")
open('scratch/build.py','w').write(s)
