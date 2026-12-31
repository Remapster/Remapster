s=open('scratch/build.py').read()
a="s=open('drawing.svg').read()"
assert a in s
s=s.replace(a,a+"\ns=s[:s.index('</defs>')+7]+'\\n</svg>\\n'")
open('scratch/build.py','w').write(s)
