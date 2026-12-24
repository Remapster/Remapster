s=open('scratch/build.py').read()
s=s.replace("s=open('drawing.svg').read()","s=open('drawing.svg').read().split('</defs>')[0]+'</defs>\\n</svg>'")
open('scratch/build.py','w').write(s)
