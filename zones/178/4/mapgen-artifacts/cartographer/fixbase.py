s=open('scratch/build.py').read()
s=s.replace("s=open('drawing.svg').read()\n","s=open('drawing.svg').read()\nif '</defs>' in s: s=s[:s.index('</defs>')+7]+'\\n</svg>\\n'\n")
open('scratch/build.py','w').write(s)
